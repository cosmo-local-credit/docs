#!/usr/bin/env python3
"""Promote a fully reviewed, line-accounted Terms translation correction.

The approved English source is never changed. Original source and target
snapshots remain available, and unchanged target lines must match exactly.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I18N = ROOT / 'docs/i18n'


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def without_notice(text):
    lines = text.splitlines()
    if not lines[2].startswith('> **') or lines[3]:
        raise ValueError('Expected the existing controlling-English notice')
    del lines[2:4]
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('locale')
    args = parser.parse_args()
    locale = args.locale
    work = I18N / 'drafts/terms-finalization' / locale
    candidate = read(work / 'final-review.json')
    report_path = I18N / f'terms-review.{locale}.json'
    report = read(report_path)
    english_text = (ROOT / 'docs/pages/governance/terms.md').read_text()
    original_source = read(work / 'prior-source.json')
    original_target = read(ROOT / report['previousTarget'])
    target_path = ROOT / f'docs/pages/{locale}/governance/terms.md'
    actual = target_path.read_text()
    proposed = (work / 'terms.md').read_text()
    if digest(actual) != report['sha256'] or candidate['sourceSha256'] != digest(english_text):
        raise ValueError('Source or target changed after candidate preparation')
    if candidate['status'] != 'review-complete':
        raise ValueError('Independent checking and direct review must be completed')
    units = candidate['units']
    manual = candidate.get('manualReview', {})
    if (manual.get('unitsReviewed') != len(units)
            or manual.get('lowConfidenceUnitsReviewed') != sum(u['similarity'] < .45 for u in units)):
        raise ValueError('Review coverage is incomplete')
    english, before = english_text.splitlines(), original_source['text'].splitlines()
    previous, current = without_notice(original_target['text']), without_notice(proposed)
    origins = candidate['lineOrigins']
    if len(current) != len(english) or len(origins) != len(english):
        raise ValueError('Line coverage differs from the approved English source')
    seen = set()
    for index, origin in enumerate(origins):
        if 'previousLine' in origin:
            old = origin['previousLine'] - 1
            if english[index] != before[old] or current[index] != previous[old]:
                raise ValueError(f'Unreviewed change at line {index+1}')
        elif origin.get('blank'):
            if english[index].strip() or current[index].strip():
                raise ValueError('Blank line changed')
        else:
            unit = units[origin['unit']]
            seen.add(origin['unit'])
            if (unit['source'] != english[index] or unit['translation'] != current[index]
                    or not unit.get('backTranslation') or not unit.get('reviewDecision')):
                raise ValueError(f'Unreviewed translation at line {index+1}')
    if seen != set(range(len(units))):
        raise ValueError('Some reviewed units are not represented in the target')
    if proposed.splitlines()[2] != actual.splitlines()[2]:
        raise ValueError('This correction must preserve the already reviewed notice')
    source_path = I18N / 'reviewed-sources/terms-finalization' / f'english-{original_source["sha256"]}.json'
    if digest(original_source['text']) != original_source['sha256']:
        raise ValueError('Original source snapshot differs')
    save(source_path, original_source)
    report.update(scope='approved-source-reconciliation', status='review-complete',
                  sourceSha256=digest(english_text), reviewedBodySourceSha256=digest(english_text),
                  sha256=digest(proposed), previousSource=str(source_path.relative_to(ROOT)),
                  previousSourceSha256=original_source['sha256'], units=units,
                  lineOrigins=origins, manualReview=manual,
                  reviewMethod='Targeted semantic and clarity correction; independent back-translation and direct English comparison. All other body lines retained exactly.')
    manifest_path = I18N / f'translation-manifest.{locale}.json'
    manifest = read(manifest_path)
    entry = manifest['pages']['/governance/terms']
    entry['sourceSha256'] = digest(english_text)
    entry['locales'][locale].update(sha256=digest(proposed),
        review={'status': 'review-complete', 'date': '19 December 2026',
                'report': report_path.name, 'units': len(units),
                'scope': 'Only the listed implementation/definition units; other body lines unchanged'})
    target_path.write_text(proposed)
    save(report_path, report)
    save(manifest_path, manifest)
    print(f'{locale}: promoted {len(units)} reviewed Terms units; English and all other body lines preserved')


if __name__ == '__main__':
    main()
