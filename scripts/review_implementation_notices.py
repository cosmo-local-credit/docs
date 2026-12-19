#!/usr/bin/env python3
"""Independently check curated dated publication notices, without promotion."""
import argparse
import hashlib
import json
from difflib import SequenceMatcher
from pathlib import Path
from generate_documentation_translations import CachedTranslator, MadladTranslator

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--locales', nargs='+', required=True)
    parser.add_argument('--cache', type=Path, required=True)
    args = parser.parse_args()
    copy = json.loads((ROOT / 'docs/i18n/production-notices.json').read_text())
    source = dict(copy['publication'], date=copy['date'])
    digest = hashlib.sha256(json.dumps(source, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
    engine = CachedTranslator(MadladTranslator(Path('/home/wor/.cache/clc-translation-models/madlad400-3b-mt-ct2-int8'), 12), args.cache)
    for locale in args.locales:
        work = ROOT / 'docs/i18n/drafts/implementation-notices' / locale
        target = json.loads((work / 'curated.json').read_text())
        if set(source) != set(target) or any(not isinstance(s, str) or not s.strip() for s in target.values()):
            raise ValueError(f'{locale}: incomplete notice keys or empty strings')
        keys = list(source)
        back = engine.translate_many([target[k] for k in keys], locale, 'en', beam_size=1)
        units = [{'key': key, 'source': source[key], 'translation': target[key], 'backTranslation': value,
                  'similarity': round(SequenceMatcher(None, source[key].casefold(), value.casefold(), autojunk=False).ratio(), 4)}
                 for key, value in zip(keys, back)]
        report = {'locale': locale, 'status': 'awaiting-final-review', 'sourceSha256': digest,
                  'backTranslationModel': 'madlad400-3b-mt-ct2-int8', 'units': units}
        (work / 'final-review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        print(f'{locale}: all {len(units)} notice units independently checked; direct meaning/clarity review required', flush=True)


if __name__ == '__main__':
    main()
