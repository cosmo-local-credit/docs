#!/usr/bin/env python3
"""Render/check targeted Terms corrections outside public routes.

The previous target and every unchanged line remain exact. Promotion is a
separate manual review step; this tool cannot change a public legal page.
"""
import argparse
import hashlib
import json
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('locale')
    parser.add_argument('--phase', choices=['render', 'verify'], required=True)
    parser.add_argument('--cache', type=Path)
    args = parser.parse_args()
    work = ROOT / 'docs/i18n/drafts/terms-finalization' / args.locale
    if args.phase == 'render':
        from reconcile_routing_translations import localize_links
        units = json.loads((work / 'source-units.json').read_text())
        translations = json.loads((work / 'curated.json').read_text())
        current = (ROOT / 'docs/pages' / args.locale / 'governance/terms.md').read_text()
        review = json.loads((ROOT / 'docs/i18n' / f'terms-review.{args.locale}.json').read_text())
        previous = json.loads((ROOT / review['previousTarget']).read_text())['text'].splitlines()
        notice = current.splitlines()[2]
        del previous[2:4]
        origins = json.loads((work / 'line-origins.json').read_text())
        for index, unit in enumerate(units):
            unit['translation'] = localize_links(translations[str(index)], args.locale)
        lines = [previous[o['previousLine']-1] if 'previousLine' in o else '' if 'blank' in o else units[o['unit']]['translation'] for o in origins]
        lines[2:2] = [notice, '']
        (work / 'terms.md').write_text('\n'.join(lines) + '\n')
        source = (ROOT / 'docs/pages/governance/terms.md').read_bytes()
        report = {'locale': args.locale, 'status': 'awaiting-independent-review', 'sourceSha256': hashlib.sha256(source).hexdigest(), 'lineOrigins': origins, 'units': units}
        (work / 'candidate-review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        print(f'{args.locale}: rendered {len(units)} changed units; public Terms unchanged')
        return
    if not args.cache:
        parser.error('--cache is required for independent verification')
    from generate_documentation_translations import CachedTranslator, MadladTranslator
    from review_software_translation import prose
    report = json.loads((work / 'candidate-review.json').read_text())
    engine = CachedTranslator(MadladTranslator(Path('/home/wor/.cache/clc-translation-models/madlad400-3b-mt-ct2-int8'), 12), args.cache)
    back = engine.translate_many([prose(u['translation']) for u in report['units']], args.locale, 'en', beam_size=1)
    for unit, translation in zip(report['units'], back):
        unit['backTranslation'] = translation
        unit['similarity'] = round(SequenceMatcher(None, prose(unit['source']).casefold(), translation.casefold(), autojunk=False).ratio(), 4)
    report['status'] = 'awaiting-final-review'
    report['backTranslationModel'] = 'madlad400-3b-mt-ct2-int8'
    (work / 'final-review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(f'{args.locale}: independently checked all {len(back)} changed Terms units; direct legal-meaning review remains required')


if __name__ == '__main__':
    main()
