#!/usr/bin/env python3
"""Verify every English video's DOCX contains exactly its Markdown text.

Pandoc is a maintainer tool, not a website build dependency. Use --build to
regenerate exports; without it this command is read-only.
"""
import argparse
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def plain(path):
    return subprocess.check_output(
        ['pandoc', str(path), '-t', 'plain', '--wrap=none'], text=True
    ).replace('\r\n', '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true')
    args = parser.parse_args()
    sources = sorted((ROOT / 'video-scripts/en').glob('*.md'))
    if len(sources) != 5:
        raise ValueError('Expected all five separate video scripts')
    for source in sources:
        target = source.with_suffix('.docx')
        if args.build:
            subprocess.run(['pandoc', str(source), '-o', str(target)], check=True)
        expected, actual = plain(source), plain(target)
        if expected != actual:
            raise ValueError(f'{target.name}: exported text differs from Markdown')
        print(f'{source.name}: exact DOCX text match; {hashlib.sha256(expected.encode()).hexdigest()[:12]}')


if __name__ == '__main__':
    main()
