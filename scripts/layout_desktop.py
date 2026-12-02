"""Reposition content bands while extending only their lateral backgrounds."""

import json
from dataclasses import dataclass

from reportlab.lib.utils import ImageReader


@dataclass(frozen=True)
class Band:
    top: int
    bottom: int
    pixels_to_width: float
    source_edges: tuple
    target_edges: tuple

    @property
    def height_ratio(self):
        return (self.bottom - self.top) * self.pixels_to_width


def pair(value, label, low, high, *, pixels=False):
    types = (int,) if pixels else (int, float)
    if (
        not isinstance(value, list)
        or len(value) != 2
        or any(type(number) not in types for number in value)
        or not low <= value[0] < value[1] <= high
    ):
        raise ValueError(f"{label}: informe duas posições crescentes entre {low} e {high}.")
    return value


def full_band(block, top, bottom):
    return Band(top, bottom, 1 / block.width, (0, block.width), (0, 1))


def adjusted_band(block, data, window, label):
    top, bottom = pair(data.get("linhas", [0, block.height]), f"{label}.linhas", 0, block.height, pixels=True)
    left, right = pair(data.get("conteudo"), f"{label}.conteudo", 0, block.width, pixels=True)
    start, end = pair(data.get("janela", window), f"{label}.janela", 0, 1)
    if left == 0 or right == block.width:
        raise ValueError(f"{label}: preserve fundo lateral dos dois lados da faixa.")
    limits = data.get("limites", [max(1, left // 2), (right + block.width) // 2])
    inner_left, inner_right = pair(limits, f"{label}.limites", 1, block.width - 1, pixels=True)
    if inner_left > left or inner_right < right:
        raise ValueError(f"{label}: os limites de fundo precisam ficar fora do conteúdo.")
    scale = (end - start) / (right - left)
    target_left = start + (inner_left - left) * scale
    target_right = start + (inner_right - left) * scale
    if not 0 < target_left < target_right < 1:
        raise ValueError(f"{label}: a janela e os limites deixam fundo insuficiente na página.")
    return Band(
        top, bottom, scale,
        (0, inner_left, inner_right, block.width),
        (0, target_left, target_right, 1),
    )


def read_layout(path, blocks):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or not isinstance(data.get("faixas"), list):
        raise ValueError("O layout desktop precisa de um objeto com janela e faixas.")
    window = pair(data.get("janela"), "janela", 0, 1)
    adjustments = [[] for _ in blocks]
    for index, item in enumerate(data["faixas"], 1):
        label = f"Faixa {index}"
        number = item.get("bloco") if isinstance(item, dict) else None
        if type(number) is not int or not 1 <= number <= len(blocks):
            raise ValueError(f"{label}: bloco deve ser um número entre 1 e {len(blocks)}.")
        adjustments[number - 1].append(adjusted_band(blocks[number - 1], item, window, label))

    all_bands = []
    for number, (block, group) in enumerate(zip(blocks, adjustments), 1):
        bands = []
        end = 0
        for band in sorted(group, key=lambda entry: entry.top):
            if band.top < end:
                raise ValueError(f"Bloco {number}: as faixas se sobrepõem.")
            if band.top > end:
                bands.append(full_band(block, end, band.top))
            bands.append(band)
            end = band.bottom
        if end < block.height:
            bands.append(full_band(block, end, block.height))
        all_bands.append(bands)
    return all_bands


def draw_bands(pdf, block, bands, width, position):
    image = ImageReader(block)
    for band in bands:
        scale_y = width * band.pixels_to_width
        band_height = width * band.height_ratio
        position -= band_height
        image_bottom = position - (block.height - band.bottom) * scale_y

        for x0, x1, dst0, dst1 in zip(
            band.source_edges, band.source_edges[1:],
            band.target_edges, band.target_edges[1:],
        ):
            left, right = width * dst0, width * dst1
            scale_x = (right - left) / (x1 - x0)
            pdf.saveState()
            clip = pdf.beginPath()
            clip.rect(left, position, right - left, band_height)
            pdf.clipPath(clip, stroke=0, fill=0)
            pdf.drawImage(
                image, left - x0 * scale_x, image_bottom,
                block.width * scale_x, block.height * scale_y,
            )
            pdf.restoreState()
    return position
