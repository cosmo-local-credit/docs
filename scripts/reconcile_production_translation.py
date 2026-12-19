#!/usr/bin/env python3
"""Reconcile one production revision outside public routes.

Prepare the exact changed-line inventory, render a curated semantic/clarity
draft, then independently back-translate every changed unit. This command never
promotes, commits, publishes, or changes an English source.
"""
import argparse
import hashlib
import json
import re
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I18N = ROOT / 'docs/i18n'
PAGES = ROOT / 'docs/pages'


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def snapshot(path):
    text = (ROOT / path).read_text()
    return json.loads(text)['text'] if path.endswith('.json') else text


def localized_links(value, locale):
    # Only documentation paths; preserve external, mail, assets and identifiers.
    headings = load(I18N / 'heading-map.json')
    def target(match):
        path = match[1]
        route, separator, anchor = path.partition('#')
        mapping = headings.get(route, {})
        if separator and anchor in mapping.get('en', []):
            index = mapping['en'].index(anchor)
            anchor = mapping[locale][index]
        return f'](/{locale}{route}{separator}{anchor})'
    return re.sub(r'\]\((/(?:introduction|protocol|governance)/[^)]+)\)', target, value)


def prepare(locale, work, registry):
    state = registry['locales'][locale]
    if state['status'] != 'pending':
        raise ValueError('Prepare only a pending locale; preserve completed reviews')
    queue = [code for code in registry['locales'] if code != 'en']
    for previous in queue[:queue.index(locale)]:
        earlier = registry['locales'][previous]
        if earlier['status'] != 'current':
            raise ValueError(f'Complete {previous} before starting {locale}')
        evidence = load(I18N / earlier['reviewReport']).get('releaseValidation', {})
        if evidence.get('buildResult') != 'passed' or not evidence.get('browserScenarios'):
            raise ValueError(f'{previous} still needs its complete build/browser checkpoint')
    templates, pages, units = {}, {}, []
    for route, entry in registry['source']['routes'].items():
        source = (PAGES / entry['source']).read_text()
        prior = state['pages'][route]
        before = snapshot(entry['reviewedSnapshots'][prior['sourceSha256']])
        old_target = (PAGES / locale / entry['source']).read_text()
        assert digest(source) == entry['sha256']
        assert digest(old_target) == prior['sha256']
        local = old_target.splitlines()
        if route == '/governance/privacy':
            assert local[2].startswith('> **')
            del local[2:4]
        old, new = before.splitlines(), source.splitlines()
        if len(old) != len(local):
            raise ValueError(f'{locale}{route}: explicit section reconciliation required ({len(old)} / {len(local)} lines)')
        result, origins = [], []
        for op, a, b, c, d in SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if op == 'equal':
                result.extend(local[a:b])
                origins.extend({'previousLine': n + 1} for n in range(a, b))
                continue
            if op == 'delete':
                continue
            for n in range(c, d):
                line = new[n]
                if not line.strip():
                    result.append(line)
                    origins.append({'blank': True})
                    continue
                index = len(units)
                units.append({'index': index, 'route': route, 'line': n + 1,
                              'source': line,
                              'previousTranslation': local[a:a + (b - a)] if op == 'replace' else []})
                result.append(f'@@CLCUNIT{index:06d}@@')
                origins.append({'unit': index})
        assert len(result) == len(new)
        templates[route] = '\n'.join(result) + '\n'
        pages[route] = {'source': entry['source'], 'sourceSha256': digest(source),
                        'previousSourceSha256': prior['sourceSha256'],
                        'previousSha256': digest(old_target), 'lineOrigins': origins}
        path = work / 'previous' / entry['source']
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(old_target)
    save(work / 'templates.json', templates)
    save(work / 'source-units.json', units)
    save(work / 'candidate.json', {'locale': locale, 'status': 'prepared',
                                 'pages': pages, 'revisionDate': registry['revisionDate'],
                                 'source': {k: v for k, v in registry['source'].items() if k != 'routes'}})
    print(f'{locale}: {len(units)} changed complete-line units; earlier translations retained. No public files changed.', flush=True)


def render(locale, work):
    units, curated = load(work / 'source-units.json'), load(work / 'curated.json')
    if set(curated) != {str(u['index']) for u in units}:
        raise ValueError('Curated draft must cover exactly every changed unit')
    candidate = load(work / 'candidate.json')
    catalog = load(I18N / 'policy-locales.json')['locales'][locale]
    templates = load(work / 'templates.json')
    for route, template in templates.items():
        for unit in [u for u in units if u['route'] == route]:
            target = curated[str(unit['index'])]
            if not isinstance(target, str) or not target.strip() or '\n' in target:
                raise ValueError(f'Invalid complete-line unit {unit["index"]}')
            template = template.replace(f'@@CLCUNIT{unit["index"]:06d}@@', localized_links(target, locale))
        if '@@CLCUNIT' in template:
            raise ValueError('Unresolved candidate marker')
        if route == '/governance/privacy':
            lines = template.splitlines()
            lines[2:2] = [f'> **{catalog["notice"]["title"]}** {catalog["notice"]["body"]} [{catalog["notice"]["englishSource"]}]({route})', '']
            template = '\n'.join(lines) + '\n'
        path = work / 'pages' / candidate['pages'][route]['source']
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template)
    print(f'{locale}: rendered reviewed-draft candidates; independent verification remains.', flush=True)


def verification_segments(value, limit=700):
    """Bound checking inputs while preserving all non-whitespace characters."""
    segments, current = [], ''
    for sentence in re.split(r'(?<=[.!?།])\s+|(?<=[।。！？])\s*', value):
        for word in re.findall(r'\S+\s*', sentence):
            word = word.strip()
            if current and len(current) + len(word) + 1 > limit:
                segments.append(current)
                current = ''
            current = f'{current} {word}'.strip()
        if current:
            segments.append(current)
            current = ''
    assert re.sub(r'\s+', '', ' '.join(segments)) == re.sub(r'\s+', '', value)
    return segments


def verify(locale, work, cache, model, threads, segmented=False):
    from generate_documentation_translations import CachedTranslator, MadladTranslator
    from review_software_translation import prose
    units, curated = load(work / 'source-units.json'), load(work / 'curated.json')
    translator = CachedTranslator(MadladTranslator(model, threads), cache, batch_size=32)
    translations = [curated[str(u['index'])] for u in units]
    inputs = [verification_segments(prose(t)) if segmented else [prose(t)] for t in translations]
    flat = [part for parts in inputs for part in parts]
    checked = iter(translator.translate_many(flat, locale, 'en', beam_size=1))
    for unit, target, parts in zip(units, translations, inputs, strict=True):
        backward = [next(checked) for _ in parts]
        back = ' '.join(backward)
        unit.update(translation=target, backTranslation=back,
                    similarity=round(SequenceMatcher(None, prose(unit['source']).casefold(), back.casefold(), autojunk=False).ratio(), 4))
        if segmented:
            unit['verificationSegments'] = [dict(text=part, backTranslation=result) for part, result in zip(parts, backward, strict=True)]
    report = load(work / 'candidate.json')
    report.update(status='awaiting-manual-review', method='Changed-unit semantic reconciliation, natural-language clarity pass, independent machine back-translation and direct meaning review.',
                  model=model.name, units=units)
    if segmented:
        report['verificationMethod'] = 'Sentence-bounded checking-model inputs including Tibetan, Hindi and Chinese punctuation; split further at whitespace above 700 characters. All non-whitespace input characters preserved in order, with individual input/output segments retained.'
    for route, entry in report['pages'].items():
        entry['sha256'] = digest((work / 'pages' / entry['source']).read_text())
    save(work / 'final-review.json', report)
    print(f'{locale}: independently back-translated {len(units)} units; {sum(u["similarity"] < .45 for u in units)} low-confidence results require direct review.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--locale', required=True)
    parser.add_argument('--workspace', type=Path)
    parser.add_argument('--phase', choices=['prepare', 'render', 'verify'], required=True)
    parser.add_argument('--model', type=Path, default=Path('/home/wor/.cache/clc-translation-models/madlad400-3b-mt-ct2-int8'))
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--threads', type=int, default=8)
    parser.add_argument('--segmented-verification', action='store_true', help='Back-translate sentence-bounded inputs without dropping long-paragraph tails')
    args = parser.parse_args()
    work = args.workspace or I18N / 'drafts/production-2026-12-19' / args.locale
    if args.phase == 'prepare':
        prepare(args.locale, work, load(I18N / 'production-alignment.json'))
    elif args.phase == 'render':
        render(args.locale, work)
    else:
        if not args.cache:
            parser.error('--cache must point outside Git for verification')
        if args.cache.resolve().is_relative_to(ROOT):
            parser.error('Keep translation caches outside the repository')
        verify(args.locale, work, args.cache, args.model, args.threads, args.segmented_verification)


if __name__ == '__main__':
    main()
