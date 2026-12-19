#!/usr/bin/env python3
"""Audit every current White Paper without rewriting published artifacts.

Requires the maintainer's TeX/PDF tools and existing matching build outputs.
This is deliberately separate from the Cloudflare website build.
"""
import argparse
import hashlib
import json
import re
import subprocess
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from build_white_paper_tex import build

ROOT = Path(__file__).resolve().parents[1]


def output(*args):
    return subprocess.run(args, cwd=ROOT, check=True, text=True, capture_output=True).stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    parser.add_argument('--review-date', default=datetime.now(timezone.utc).strftime('%d %B %Y').lstrip('0'))
    args = parser.parse_args()
    registry = json.loads((ROOT / 'docs/i18n/white-paper-release.json').read_text())
    results = []
    for locale, state in registry['locales'].items():
        assert state['status'] == 'current' and state['version'] == '1.00', f'{locale}: publication is not current v1.00'
        stem = 'clc_white_paper' + ('' if locale == 'en' else '_' + locale)
        tex = ROOT / 'white-paper' / (stem + '.tex')
        assert tex.read_text() == build(locale), f'{locale}: generated TeX differs from the tracked source'
        name = 'Cosmo-Local-Credit-CLC-White-Paper-v1.00' + ('' if locale == 'en' else '-' + locale) + '.pdf'
        pdf = ROOT / 'docs/public/white-paper' / name
        directory = ROOT / 'white-paper/build' / ('' if locale == 'en' else locale)
        built = directory / (stem + '.pdf')
        assert pdf.read_bytes() == built.read_bytes(), f'{locale}: public PDF differs from its actual compiler output'
        output('qpdf', '--check', str(pdf))
        info = output('pdfinfo', str(pdf))
        assert re.search(r'^Title:.*White Paper v1\.00', info, re.M), f'{locale}: PDF title/version differs'
        language = output('mutool', 'show', str(pdf), 'trailer/Root/Lang').strip()
        expected = 'zh-CN' if locale == 'zh' else 'fil-PH' if locale == 'fil' else locale
        assert language == f'({expected})', f'{locale}: PDF language differs: {language}'
        fonts = output('pdffonts', str(pdf))
        rows = fonts.splitlines()[2:]
        assert rows, f'{locale}: missing fonts'
        for line in rows:
            fields = re.search(r'\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$', line)
            assert fields and fields[1] == 'yes', f'{locale}: unembedded font: {line}'
        text = output('pdftotext', '-enc', 'UTF-8', str(pdf), '-')
        assert len(text) > 20000 and '\ufffd' not in text, f'{locale}: incomplete text extraction or replacement glyph'
        normalized = unicodedata.normalize('NFKC', text)
        normalized = ''.join(str(unicodedata.digit(c)) if c.isdecimal() else c for c in normalized)
        # Respect translated grouping (26 367, 26.367, 26,367), rather than
        # requiring the English display convention in every PDF.
        quantities = {int(re.sub(r'\D', '', value)) for value in re.findall(r'(?<!\d)\d{1,3}(?:[,.\s]\d{3})+(?!\d)|(?<!\d)\d{4,}(?!\d)', normalized)}
        assert '1.00' in text and {26367, 285197} <= quantities, f'{locale}: version or preserved historical figures missing'
        cover = unicodedata.normalize('NFKC', text.split('\f')[0])
        assert state['translationPublicationDate'] in cover, f'{locale}: cover publication date differs'
        log = (directory / (stem + '.log')).read_text(errors='replace')
        assert 'Missing character:' not in log, f'{locale}: compiler reported a missing glyph'
        results.append({'locale': locale, 'version': '1.00', 'sourcePublicationDate': registry['source']['publicationDate'],
                        'translationPublicationDate': state['translationPublicationDate'], 'pdf': str(pdf.relative_to(ROOT)),
                        'pdfSha256': digest(pdf), 'texSha256': digest(tex), 'bytes': pdf.stat().st_size,
                        'pdfLanguage': expected, 'embeddedFonts': len(rows), 'extractedCharacters': len(text),
                        'trackedTexMatchesFreshGeneration': True, 'publicPdfMatchesFinalBuildOutput': True,
                        'pdfSyntax': 'passed', 'missingGlyphs': False})
        print(f'{locale}: current v1.00, exact TeX/build/PDF match, embedded fonts, language and text passed', flush=True)
    if args.report:
        args.report.write_text(json.dumps({'reviewDate': args.review_date, 'status': 'passed',
            'scope': 'Read-only verification of all current editions; archived editions remain protected by the website release gate.',
            'publications': results}, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
