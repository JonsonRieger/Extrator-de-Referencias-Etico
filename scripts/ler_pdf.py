"""Renderize miniaturas de um PDF ou detalhe de uma faixa vertical para análise."""

import argparse
from pathlib import Path

import fitz


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--pagina", type=int, help="Página a partir de 1. O padrão inclui todas.")
    parser.add_argument("--faixa", nargs=2, type=float, default=(0, 1), metavar=("INICIO", "FIM"))
    parser.add_argument("--largura", type=int, default=850, help="Largura desejada em pixels.")
    args = parser.parse_args()
    start, end = args.faixa
    if not 0 <= start < end <= 1 or not 1 <= args.largura <= 4096:
        parser.error("Use 0 ≤ início < fim ≤ 1 e largura entre 1 e 4096 pixels.")
    args.saida.mkdir(parents=True, exist_ok=True)
    if any(args.saida.iterdir()):
        parser.error("Escolha um diretório de saída vazio.")
    with fitz.open(args.pdf) as doc:
        if doc.needs_pass or not doc.page_count:
            parser.error("Forneça um PDF aberto para leitura e com pelo menos uma página.")
        if args.pagina is not None and not 1 <= args.pagina <= doc.page_count:
            parser.error("Página fora do intervalo.")
        pages = range(doc.page_count) if args.pagina is None else [args.pagina - 1]
        for index in pages:
            page = doc[index]
            rect = page.rect
            clip = fitz.Rect(rect.x0, rect.y0 + start * rect.height,
                             rect.x1, rect.y0 + end * rect.height)
            scale = min(args.largura / clip.width, 6000 / clip.height)
            image = page.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=clip, alpha=False)
            path = args.saida / f"pagina-{index + 1:03d}.png"
            image.save(str(path))
            print(f"{path} · {image.width} × {image.height} px")


if __name__ == "__main__":
    main()
