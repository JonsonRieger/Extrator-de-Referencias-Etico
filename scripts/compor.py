"""Composite a continuous background and ordered transparent artwork at native working scale."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps


def integer(value, label, positive=False):
    if type(value) is not int or (positive and value <= 0):
        raise ValueError(f"Confira o valor inteiro de {label}.")
    return value


def compose(plan, directory):
    width = integer(plan["largura"], "largura", positive=True)
    height = integer(plan["altura"], "altura", positive=True)
    result = Image.new("RGBA", (width, height), plan.get("cor", "white"))
    layers = plan["camadas"]
    if not isinstance(layers, list) or not layers:
        raise ValueError("Informe as camadas na ordem de pintura.")
    for entry in layers:
        path = directory / entry["imagem"]
        with Image.open(path) as source:
            layer = ImageOps.exif_transpose(source).convert("RGBA")
        if entry.get("recorte"):
            low, high = layer.getchannel("A").getextrema()
            if low > 8 or low == high:
                raise ValueError(f"Confira a transparência real do recorte em {path.name}.")
        target_width = integer(entry.get("largura", layer.width), "largura da camada", positive=True)
        if target_width != layer.width:
            target_height = max(1, round(layer.height * target_width / layer.width))
            layer = layer.resize((target_width, target_height), Image.Resampling.LANCZOS)
        x = integer(entry.get("x", 0), "x")
        y = integer(entry.get("y", 0), "y")
        if x >= width or y >= height or x + layer.width <= 0 or y + layer.height <= 0:
            raise ValueError(f"A camada {path.name} ficou inteiramente fora da composição.")
        result.alpha_composite(layer, dest=(x, y))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plano", type=Path)
    parser.add_argument("--saida", required=True, type=Path)
    args = parser.parse_args()
    if args.saida.suffix.lower() != ".png":
        parser.error("Use um arquivo PNG como saída.")
    try:
        plan = json.loads(args.plano.read_text(encoding="utf-8-sig"))
        image = compose(plan, args.plano.parent)
        args.saida.parent.mkdir(parents=True, exist_ok=True)
        with args.saida.open("xb") as stream:
            image.save(stream, "PNG")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
