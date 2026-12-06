#!/usr/bin/env python3
"""Converte todos os PDFs de uma pasta em arquivos .md de texto simples.

Uso:
    python3 inbox/RFB/_ferramentas/pdf_para_md.py [pasta_pdfs]

Se pasta_pdfs for omitido, usa inbox/RFB/Direito-Tributario.
Saida: <pasta_pdfs>/md/<nome_base>.md
"""

import os
import re
import sys
from pathlib import Path

import pymupdf


def sort_key(path: Path):
    m = re.match(r"^(\d+)\.", path.name)
    return (int(m.group(1)) if m else 999999, path.name.lower())


def convert_folder(folder: Path) -> int:
    if not folder.is_dir():
        print(f"ERRO: pasta nao encontrada: {folder}", file=sys.stderr)
        return 1

    out_dir = folder / "md"
    out_dir.mkdir(parents=True, exist_ok=True)

    pdfs = sorted(folder.glob("*.pdf"), key=sort_key)
    if not pdfs:
        print(f"Nenhum PDF encontrado em: {folder}")
        return 0

    total_pages = 0
    total_chars = 0
    total_empty = 0

    print(f"Pasta: {folder}")
    print(f"Saida: {out_dir}")
    print(f"Total de PDFs: {len(pdfs)}")
    print("ARQUIVO\tPAGINAS\tCARACTERES\tPAGINAS_SEM_TEXTO")

    for pdf_path in pdfs:
        doc = pymupdf.open(pdf_path)
        num_pages = len(doc)
        empty_pages = []
        chunks = [
            f"PDF de origem: {pdf_path.name}",
            f"Numero de paginas: {num_pages}",
            "",
        ]
        char_count = 0

        for idx, page in enumerate(doc, start=1):
            text = page.get_text() or ""
            stripped = text.strip()
            if not stripped:
                empty_pages.append(idx)
            char_count += len(text)
            chunks.append(f"[p. {idx}]")
            chunks.append(text.rstrip())
            chunks.append("")

        doc.close()

        out_path = out_dir / f"{pdf_path.stem}.md"
        out_path.write_text("\n".join(chunks), encoding="utf-8")

        total_pages += num_pages
        total_chars += char_count
        total_empty += len(empty_pages)

        empty_str = (
            f"{len(empty_pages)} ({','.join(map(str, empty_pages))})"
            if empty_pages
            else "0"
        )
        print(f"{pdf_path.name}\t{num_pages}\t{char_count}\t{empty_str}")

    print(f"TOTAL\t{total_pages}\t{total_chars}\t{total_empty}")
    return 0


def main() -> int:
    target = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path("inbox/RFB/Direito-Tributario")
    )
    return convert_folder(target)


if __name__ == "__main__":
    raise SystemExit(main())
