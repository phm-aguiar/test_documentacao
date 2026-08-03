#!/usr/bin/env python3
"""Remove frontmatter YAML contendo apenas 'resumo:' no topo dos arquivos Markdown em wiki/_raw.

Uso:
  python scripts/remove_resumo_frontmatter.py [--apply] [--backup] [--path PATH]

Por padrão faz dry-run (não escreve). Use --apply para sobrescrever.
"""
from pathlib import Path
import argparse
import sys
import re


def has_only_resumo_frontmatter(text: str) -> (bool, int):
    # retorna (True, end_index) se frontmatter no topo contém apenas 'resumo:' linhas
    if not text.startswith('---'):
        return False, 0
    lines = text.splitlines(keepends=True)
    # encontre a linha que é exatamente '---' de encerramento (a partir da segunda linha)
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == '---':
            end_idx = idx
            break
    if end_idx is None:
        return False, 0

    # examine as linhas entre 1..end_idx-1
    content_lines = [l.strip() for l in lines[1:end_idx]]
    # remove vazios e comentários
    meaningful = [l for l in content_lines if l and not l.startswith('#')]
    if not meaningful:
        return True, end_idx

    for l in meaningful:
        if re.match(r'^resumo\s*:\s*(".*"|\".*\"|\'.*\'|.*)?$', l, re.IGNORECASE):
            continue
        # allow YAML folded or literal block indicators (| or >) followed by indented lines
        if re.match(r'^resumo\s*:\s*(\||>)\s*$', l, re.IGNORECASE):
            continue
        return False, 0

    return True, end_idx


def remove_frontmatter(text: str, end_idx: int) -> str:
    lines = text.splitlines(keepends=True)
    # remove frontmatter including the closing '---' line
    remaining = ''.join(lines[end_idx+1:])
    # strip one leading newline if present
    if remaining.startswith('\n'):
        remaining = remaining[1:]
    return remaining


def process_file(path: Path, apply: bool = False, backup: bool = False) -> (bool, str):
    text = path.read_text(encoding='utf-8')
    ok, end_idx = has_only_resumo_frontmatter(text)
    if not ok:
        return False, ''
    new_text = remove_frontmatter(text, end_idx)
    if apply:
        if backup:
            bak = path.with_suffix(path.suffix + '.bak')
            bak.write_text(text, encoding='utf-8')
        path.write_text(new_text, encoding='utf-8')
    return True, new_text


def main():
    ap = argparse.ArgumentParser(description="Remove YAML frontmatter contendo apenas 'resumo' no topo dos MD files")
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
    modified = []
    for f in md_files:
        total += 1
        ok, _ = process_file(f, apply=args.apply, backup=args.backup)
        if ok:
            modified.append(str(f))

    print(f'Arquivos analisados: {total}')
    print(f'Arquivos com frontmatter removível: {len(modified)}')
    for m in modified:
        print(' -', m)

    if modified and not args.apply:
        print('\nNenhuma mudança foi escrita. Rode com --apply para aplicar as alterações.')


if __name__ == '__main__':
    main()
