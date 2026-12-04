"""Assemble ordered landing-page image blocks into a single continuous PDF."""

import argparse
import math
from pathlib import Path

from PIL import Image, ImageOps
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

from layout_desktop import draw_bands, read_layout


def trim_pair(value):
    try:
        top, bottom = map(int, value.split(":"))
        if min(top, bottom) < 0:
            raise ValueError
    except ValueError as error:
        raise argparse.ArgumentTypeError("Use TOPO:BASE em pixels não negativos.") from error
    return top, bottom


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("imagens", nargs="+", type=Path, help="Blocos em ordem vertical.")
    parser.add_argument("--saida", required=True, type=Path)
    parser.add_argument("--titulo", default="Landing page visual")
    parser.add_argument("--cortes", nargs="+", type=trim_pair, metavar="TOPO:BASE")
    parser.add_argument("--layout-desktop", type=Path, help="Plano JSON de espaçamento para faixas selecionadas.")
    parser.add_argument("--previa", type=Path, help="PNG renderizado de revisão. Requer pymupdf.")
    args = parser.parse_args()
    if args.saida.suffix.lower() != ".pdf":
        parser.error("--saida deve terminar em .pdf.")
    if args.cortes and len(args.cortes) != len(args.imagens):
        parser.error("Forneça exatamente um par de cortes por imagem.")
    if args.previa and args.previa.suffix.lower() != ".png":
        parser.error("--previa deve terminar em .png.")
    if args.saida.exists() or (args.previa and args.previa.exists()):
        parser.error("A saída já existe. Escolha outro nome.")
    return args


def read_block(path, top, bottom):
    with Image.open(path) as source:
        source = ImageOps.exif_transpose(source)
        if top + bottom >= source.height:
            raise ValueError(f"O corte remove toda a altura de {path.name}.")
        block = source.crop((0, top, source.width, source.height - bottom))
        if "A" in block.getbands() or "transparency" in block.info:
            rgba = block.convert("RGBA")
            background = Image.new("RGB", rgba.size, "white")
            background.paste(rgba, mask=rgba.getchannel("A"))
            return background
        return block.convert("RGB")


def main():
    args = parse_args()
    render = None
    if args.previa:
        try:
            import fitz as render
        except ImportError as error:
            raise SystemExit("Instale pymupdf para gerar a prévia ou execute sem --previa.") from error
    cuts = args.cortes or [(0, 0)] * len(args.imagens)
    try:
        blocks = [read_block(path, *trim) for path, trim in zip(args.imagens, cuts)]
        desktop = read_layout(args.layout_desktop, blocks) if args.layout_desktop else None
        if desktop is None:
            ratio = sum(block.height / block.width for block in blocks)
        else:
            ratio = sum(band.height_ratio for bands in desktop for band in bands)
        width = min(600, max(block.width for block in blocks) * 0.5, 13_900 / ratio)
        height = width * ratio
        args.saida.parent.mkdir(parents=True, exist_ok=True)
        with args.saida.open("xb") as stream:
            pdf = canvas.Canvas(stream, pagesize=(width, height), pageCompression=1)
            pdf.setTitle(args.titulo)
            position = height
            if desktop is None:
                for block in blocks:
                    block_height = width * block.height / block.width
                    position -= block_height
                    pdf.drawImage(ImageReader(block), 0, max(0, position), width, block_height)
            else:
                for block, bands in zip(blocks, desktop):
                    position = draw_bands(pdf, block, bands, width, position)
            pdf.showPage()
            pdf.save()
        if render:
            with render.open(args.saida) as document:
                if len(document) != 1:
                    raise ValueError("A exportação não gerou uma única página.")
                page = document[0]
                scale = min(650 / page.rect.width, 6500 / page.rect.height)
                if not math.isfinite(scale) or scale <= 0:
                    raise ValueError("Tamanho inválido para renderizar a página.")
                args.previa.parent.mkdir(parents=True, exist_ok=True)
                page.get_pixmap(matrix=render.Matrix(scale, scale), alpha=False).save(args.previa)
        print(f"{len(blocks)} blocos em uma página de {width:.1f} × {height:.1f} pt. {args.saida}")
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
