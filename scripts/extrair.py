"""Extract and align sparse screenshots from a landing-page scroll recording."""

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw


@dataclass
class Frame:
    time: float
    image: Image.Image
    points: np.ndarray
    descriptors: np.ndarray | None
    gray: np.ndarray


class Video:
    def __init__(self, capture, margins):
        self.capture = capture
        self.margins = margins
        self.sift = cv2.SIFT_create(nfeatures=2300, contrastThreshold=0.02)
        self.matcher = cv2.BFMatcher()
        self.reads = 0

    def frame(self, time):
        self.capture.set(cv2.CAP_PROP_POS_MSEC, time * 1000)
        ok, raw = self.capture.read()
        if not ok:
            raise ValueError(f"Não foi possível decodificar {time:.3f}s.")
        self.reads += 1
        height, width = raw.shape[:2]
        left, top, right, bottom = self.margins
        if width - left - right < 32 or height - top - bottom < 32:
            raise ValueError("O corte deixou uma área útil menor que 32 × 32 pixels.")
        raw = raw[top:height - bottom, left:width - right]
        height, width = raw.shape[:2]
        scale = min(1.0, 900 / width, 700 / height)
        gray = cv2.cvtColor(
            cv2.resize(raw, (max(1, round(width * scale)), max(1, round(height * scale))),
                       interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY
        )
        # Ignore the edges, where scrollbars, player controls and overlays tend to live.
        mask = np.zeros_like(gray)
        x, y = round(gray.shape[1] * 0.04), round(gray.shape[0] * 0.04)
        mask[y:gray.shape[0] - y, x:gray.shape[1] - x] = 255
        keypoints, descriptors = self.sift.detectAndCompute(gray, mask)
        points = np.array([keypoint.pt for keypoint in keypoints])
        return Frame(time, Image.fromarray(cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)),
                     points, descriptors, gray)

    def offset(self, a, b):
        if a.gray.shape != b.gray.shape:
            return None
        different = cv2.absdiff(a.gray, b.gray)
        if float(np.mean(different)) < 1.3 and np.count_nonzero(different > 18) < different.size * 0.035:
            return 0
        if a.descriptors is None or b.descriptors is None or len(b.descriptors) < 2:
            return None
        matches = self.matcher.knnMatch(a.descriptors, b.descriptors, k=2)
        differences = [
            a.points[m.queryIdx] - b.points[m.trainIdx]
            for m, n in (pair for pair in matches if len(pair) == 2)
            if m.distance < 0.72 * n.distance
        ]
        if not differences:
            return None
        differences = np.array(differences)
        vertical = differences[abs(differences[:, 0]) < 2.5, 1]
        if len(vertical) < 8:
            return None
        bins = np.round(vertical / 3).astype(int)
        values, counts = np.unique(bins, return_counts=True)
        mode = 3 * values[np.argmax(counts)]
        agreeing = vertical[abs(vertical - mode) < 3]
        if len(agreeing) < 8:
            return None
        return round(float(np.median(agreeing)) * a.image.height / a.gray.shape[0])


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--passo", type=float, default=1.35, help="Intervalo inicial em segundos.")
    parser.add_argument("--corte", nargs=4, type=int, default=(0, 0, 0, 0),
                        metavar=("ESQUERDA", "TOPO", "DIREITA", "BASE"))
    parser.add_argument("--tempos", nargs="+", type=float, help="Capturas manuais em segundos.")
    parser.add_argument("--max-amostras", type=int, default=180)
    args = parser.parse_args()
    if not math.isfinite(args.passo) or args.passo < 0.10:
        parser.error("--passo deve ser de pelo menos 0,10 s.")
    if min(args.corte) < 0 or args.max_amostras < 2:
        parser.error("Use cortes não negativos e pelo menos duas amostras.")
    if args.tempos and any(not math.isfinite(time) or time < 0 for time in args.tempos):
        parser.error("Use tempos finitos e não negativos.")
    if args.tempos and len(args.tempos) > args.max_amostras:
        parser.error("O número de tempos excede --max-amostras.")
    return args


def collect(video, last_time, step, limit, save, warnings):
    anchor = video.frame(0)
    save(anchor, 0, 0)
    cursor, position, section = 0.0, 0, 0
    minimum_step = min(step, 0.12)
    while cursor < last_time and video.reads < limit:
        stride = step
        while video.reads < limit:
            time = min(cursor + stride, last_time)
            if time <= cursor:
                return
            try:
                candidate = video.frame(time)
            except ValueError:
                warnings.append(f"Falha na leitura a {time:.3f}s. Confira o trecho no vídeo.")
                return
            displacement = video.offset(anchor, candidate)
            if displacement is not None and abs(displacement) <= anchor.image.height * 0.83:
                if displacement >= 24 or (time == last_time and displacement >= 8):
                    position += displacement
                    anchor = candidate
                    save(anchor, position, section)
                # Pausas e recuos não acrescentam conteúdo ao fim da montagem.
                cursor = time
                break
            if stride > minimum_step and time - cursor > minimum_step:
                stride = max(minimum_step, stride / 2)
                continue
            # Uma quebra real pede outra faixa de referência, sem fingir alinhamento.
            warnings.append(f"Sem sobreposição confirmada perto de {time:.3f}s.")
            section += 1
            position = 0
            anchor = candidate
            cursor = time
            save(anchor, position, section)
            break
    if cursor < last_time:
        warnings.append("Limite de amostras alcançado. Confira o trecho final separadamente.")


def write_contact(records, output):
    count = min(12, len(records))
    sample = [records[i] for i in np.linspace(0, len(records) - 1, count, dtype=int)]
    columns, width, height = min(3, count), 330, 220
    sheet = Image.new("RGB", (columns * width, math.ceil(count / columns) * height), "#eceae6")
    draw = ImageDraw.Draw(sheet)
    for index, record in enumerate(sample):
        with Image.open(output / record["arquivo"]) as image:
            image.thumbnail((width - 10, height - 24))
            x = (index % columns) * width
            y = (index // columns) * height
            sheet.paste(image, (x + (width - image.width) // 2, y))
        draw.text((x + 8, y + height - 21), f'{record["segundos"]:.3f} s', fill="#272727")
    sheet.save(output / "contato.jpg", quality=88)


def write_reference(records, output, native_width, native_height):
    # Allocate only a review-resolution image, keeping native frames on disk.
    scale = min(1.0, 900 / native_width)
    spans = []
    for record in records:
        if not spans or spans[-1][0]["trecho"] != record["trecho"]:
            spans.append([])
        spans[-1].append(record)
    gap = 18

    def height_at_scale():
        return sum(round((span[-1]["deslocamento"] + native_height) * scale) for span in spans) + gap * (len(spans) - 1)

    if height_at_scale() > 14000:
        scale *= (14000 - gap * (len(spans) - 1)) / max(1, height_at_scale() - gap * (len(spans) - 1))
    width = max(1, round(native_width * scale))
    montage = Image.new("RGB", (width, height_at_scale()), "#888888")
    y = 0
    for span in spans:
        seams = [0] + [
            (before["deslocamento"] + native_height + after["deslocamento"]) // 2
            for before, after in zip(span, span[1:])
        ] + [span[-1]["deslocamento"] + native_height]
        for index, record in enumerate(span):
            start, end = seams[index:index + 2]
            top, bottom = round(start * scale), round(end * scale)
            if bottom <= top:
                continue
            offset = record["deslocamento"]
            with Image.open(output / record["arquivo"]) as frame:
                strip = frame.crop((0, start - offset, native_width, end - offset))
                strip = strip.resize((width, bottom - top), Image.Resampling.LANCZOS)
                montage.paste(strip, (0, y + top))
        y += round(seams[-1] * scale) + gap
    montage.save(output / "referencia.jpg", quality=91)


def main():
    args = parse_args()
    capture = cv2.VideoCapture(str(args.video))
    try:
        fps = capture.get(cv2.CAP_PROP_FPS)
        frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        if not capture.isOpened() or not math.isfinite(fps) or fps <= 0 or frames < 1:
            raise ValueError("Vídeo indisponível ou codec não suportado. Use MP4 compatível ou forneça frames.")
        last_time = max(0, (frames - 2) / fps)
        args.saida.mkdir(parents=True, exist_ok=True)
        if any(args.saida.iterdir()):
            raise ValueError("Use um diretório de saída vazio.")
        (args.saida / "frames").mkdir()
        video = Video(capture, args.corte)
        records, warnings = [], []

        def save(frame, offset, section):
            relative = Path("frames") / f"{len(records) + 1:03d}.png"
            frame.image.save(args.saida / relative)
            records.append({"arquivo": relative.as_posix(), "segundos": round(frame.time, 3),
                            "deslocamento": offset, "trecho": section})

        if args.tempos:
            if max(args.tempos) > (frames - 1) / fps:
                raise ValueError("Há um timestamp fora da duração do vídeo.")
            for index, time in enumerate(sorted(set(args.tempos))):
                save(video.frame(time), 0, index)
        else:
            collect(video, last_time, args.passo, args.max_amostras, save, warnings)
        with Image.open(args.saida / records[0]["arquivo"]) as first:
            width, height = first.size
        write_contact(records, args.saida)
        write_reference(records, args.saida, width, height)
        manifest = {"modo": "manual" if args.tempos else "alinhamento",
                    "amostras": video.reads, "capturas": records, "avisos": warnings}
        (args.saida / "frames.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{len(records)} capturas de {video.reads} amostras. {len(warnings)} avisos. {args.saida}")
    except (OSError, ValueError, cv2.error) as error:
        raise SystemExit(str(error)) from error
    finally:
        capture.release()


if __name__ == "__main__":
    main()
