#!/usr/bin/env python3
"""Gera 4 arquivos Markdown consolidados do cofre Nexus para o Conhecimento do Gemini Gem.

Uso:
    python3 PY/gem-bundle.py
    python3 PY/gem-bundle.py --out ~/Downloads/nexus-gem
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
import unicodedata


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / ".vault-meta" / "gem-bundle"

# Arquivos de índice de pastas que não agregam conteúdo de estudo
SKIP_BASENAMES = {
    "MATERIAS.md",
    "Erradas.md",
    "wiki.md",
    "concepts.md",
    "sources.md",
    "Claude - Controle de Estudos Diários.md",
    "Meta Guruja.md",
}


def norm_key(path: Path) -> str:
    """Chave de ordenação estável independente de NFD/NFC (macOS)."""
    return unicodedata.normalize("NFC", str(path)).casefold()


def should_skip(path: Path) -> bool:
    name_nfc = unicodedata.normalize("NFC", path.name)
    return name_nfc in SKIP_BASENAMES or path.name.startswith(".")


def collect_glob(base: Path, pattern: str) -> list[Path]:
    if not base.exists():
        return []
    files = [p for p in base.glob(pattern) if p.is_file() and not should_skip(p)]
    return sorted(files, key=norm_key)


def build_bundles() -> list[tuple[str, str, list[Path]]]:
    materias = ROOT / "MATERIAS"
    sefaz_rs = ROOT / "Detalhes" / "SEFAZ RS"
    erradas = ROOT / "Erradas"
    claude = ROOT / "Claude"
    wiki = ROOT / "wiki"
    pontos = ROOT / "Questoes" / "Pontos"

    p1_files = collect_glob(materias, "P1 - *.md")

    p2_rs_files = (
        collect_glob(materias, "P2 - *.md")
        + collect_glob(materias, "MOC - *.md")
        + collect_glob(sefaz_rs, "*.md")
    )

    erradas_files = collect_glob(erradas, "ERRO *.md")

    apoio_files: list[Path] = []
    claude_md = ROOT / "CLAUDE.md"
    if claude_md.is_file():
        apoio_files.append(claude_md)
    apoio_files.extend(collect_glob(wiki, "**/*.md"))
    apoio_files.extend(collect_glob(claude, "*.md"))
    apoio_files.extend(collect_glob(pontos, "*.md"))

    return [
        ("01-MATERIAS-P1.md", "Nexus — Matérias P1", p1_files),
        ("02-MATERIAS-P2-RS.md", "Nexus — Matérias P2, MOCs e SEFAZ-RS", p2_rs_files),
        ("03-ERRADAS.md", "Nexus — Cadernos de Erros (Erradas/)", erradas_files),
        (
            "04-CLAUDE-WIKI-PONTOS.md",
            "Nexus — CLAUDE.md, Wiki, Aulas (/tutor) e Pontos Cobrados",
            apoio_files,
        ),
    ]


def write_bundle(out_file: Path, title: str, files: list[Path], stamp: str) -> tuple[int, int]:
    parts: list[str] = [
        f"# {title}\n",
        f"_Gerado em {stamp} a partir do cofre Nexus (`pedrofn3066-maker/obsidian-code`)._\n",
        f"_Total de notas incluídas: {len(files)}_\n",
        "\n## Índice de arquivos\n",
    ]

    rel_paths = [unicodedata.normalize("NFC", str(p.relative_to(ROOT))) for p in files]
    for rel in rel_paths:
        parts.append(f"- `{rel}`\n")

    for path, rel in zip(files, rel_paths):
        content = path.read_text(encoding="utf-8", errors="replace").strip()
        parts.append(f"\n\n---\n\n<!-- ARQUIVO: {rel} -->\n# [ARQUIVO] {rel}\n\n")
        parts.append(content)
        parts.append("\n")

    text = "".join(parts)
    out_file.write_text(text, encoding="utf-8")
    return len(files), len(text.encode("utf-8"))


def fmt_mb(num_bytes: int) -> str:
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Consolida o cofre Nexus em 4 arquivos .md para subir no Conhecimento do Gemini Gem."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help=f"Pasta de saída (padrão: {DEFAULT_OUT.relative_to(ROOT)})",
    )
    args = parser.parse_args()

    out_dir = args.out.expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    bundles = build_bundles()

    total_files = 0
    total_bytes = 0
    print(f"Pasta de saída: {out_dir}\n")
    for filename, title, files in bundles:
        n_files, n_bytes = write_bundle(out_dir / filename, title, files, stamp)
        total_files += n_files
        total_bytes += n_bytes
        print(f"- {filename:<28} {n_files:>3} notas  ({fmt_mb(n_bytes)})")

    print(f"\nTotal: {total_files} notas em 4 arquivos ({fmt_mb(total_bytes)}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
