#!/usr/bin/env python3
"""Remove seções '## Relacionado' de arquivos Markdown em wiki/_raw.

Uso:
  python scripts/remove_relacionado.py [--dry-run] [--apply] [--backup]

Opções:
  --dry-run   : mostra quais arquivos seriam alterados (padrão)
  --apply     : aplica as alterações nos arquivos
  --backup    : cria arquivo de backup com sufixo .bak antes de sobrescrever
"""
from pathlib import Path
import argparse
import re
import sys


def remove_relacionado(text: str) -> (str, bool):
    lines = text.splitlines(keepends=True)
    out_lines = []
    i = 0
    changed = False
    header_re = re.compile(r'^#{1,2}\s+')
    start_re = re.compile(r'^##\s+Relacionado\b', re.IGNORECASE)

    while i < len(lines):
        if start_re.match(lines[i]):
            # found start of block; skip until next level-1 or level-2 heading
            changed = True
            i += 1
            while i < len(lines) and not header_re.match(lines[i]):
                i += 1
            # continue without appending removed block
            continue
        else:
            out_lines.append(lines[i])
            i += 1

    return ''.join(out_lines), changed


def process_file(path: Path, apply: bool = False, backup: bool = False) -> (bool, str):
    text = path.read_text(encoding='utf-8')
    new_text, changed = remove_relacionado(text)
    if not changed:
        return False, ''
    if apply:
        if backup:
            bak = path.with_suffix(path.suffix + '.bak')
            bak.write_text(text, encoding='utf-8')
        path.write_text(new_text, encoding='utf-8')
    return True, new_text


def main():
    ap = argparse.ArgumentParser(description='Remove seções "## Relacionado" em wiki/_raw')
    ap.add_argument('--apply', action='store_true', help='aplica as mudanças nos arquivos')
    ap.add_argument('--backup', action='store_true', help='cria backups .bak antes de sobrescrever')
    ap.add_argument('--path', default='wiki/_raw', help='pasta alvo (padrão: wiki/_raw)')
    args = ap.parse_args()

    p = Path(args.path)
    if not p.exists() or not p.is_dir():
        print(f'Pasta não encontrada: {p}', file=sys.stderr)
        sys.exit(2)

    md_files = sorted(p.rglob('*.md'))
    total = 0
    changed_files = []
    for f in md_files:
        ok, _ = process_file(f, apply=args.apply, backup=args.backup)
        total += 1
        if ok:
            changed_files.append(str(f))

    print(f'Arquivos analisados: {total}')
    print(f'Arquivos modificados: {len(changed_files)}')
    for c in changed_files:
        print(' -', c)

    if changed_files and not args.apply:
        print('\nNenhuma mudança foi escrita. Rode com --apply para aplicar as alterações.')


if __name__ == '__main__':
    main()
