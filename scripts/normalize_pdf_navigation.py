"""Repair only a recoverable LuaLaTeX named-destination index.

Uses qpdf's documented JSON recovery; never edits page streams or discards a
warning. The resulting PDF must pass a new strict check and exact text comparison.
"""
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def repair_navigation(pdf: Path) -> dict:
    check = subprocess.run(['qpdf', '--check', str(pdf)], text=True, capture_output=True)
    if check.returncode == 0:
        return {'status': 'already-valid'}
    if check.returncode != 3 or 'keys are not sorted in validate' not in check.stderr:
        raise RuntimeError('PDF has an unsupported structural error:\n' + check.stdout + check.stderr)
    original = pdf.read_bytes()
    text_before = subprocess.check_output(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'])
    # Full JSON inspection invokes qpdf's documented name-tree recovery. Keep
    # only its recovered destination dictionaries; omit all page/font streams.
    inspected = subprocess.run(['qpdf', '--json', '--json-stream-data=none', str(pdf)], text=True, capture_output=True)
    if inspected.returncode not in (0, 3):
        raise RuntimeError(inspected.stderr)
    data = json.loads(inspected.stdout)
    objects = data['qpdf'][1]
    def value(reference):
        return objects[f'obj:{reference}']['value'] if isinstance(reference, str) else reference
    root = value(objects['trailer']['value']['/Root'])
    destinations = value(root['/Names'])['/Dests']
    patch = {}
    def collect(reference):
        if not isinstance(reference, str):
            raise RuntimeError('Expected indirect named-destination tree objects')
        key = f'obj:{reference}'
        if key in patch:
            raise RuntimeError('Cyclic destination tree')
        entry = objects[key]
        if 'stream' in entry or set(entry) != {'value'}:
            raise RuntimeError('Destination repair must not modify a stream')
        patch[key] = entry
        for child in entry['value'].get('/Kids', []):
            collect(child)
    collect(destinations)
    with TemporaryDirectory(prefix='clc-pdf-navigation-') as directory:
        update = Path(directory) / 'destinations.json'
        fixed = Path(directory) / 'fixed.pdf'
        update.write_text(json.dumps({'qpdf': [{'jsonversion': 2}, patch]}) + '\n')
        subprocess.run(['qpdf', str(pdf), f'--update-from-json={update}', '--deterministic-id', str(fixed)], check=True)
        subprocess.run(['qpdf', '--check', str(fixed)], check=True, capture_output=True)
        text_after = subprocess.check_output(['pdftotext', '-enc', 'UTF-8', str(fixed), '-'])
        if text_before != text_after:
            raise RuntimeError('Navigation normalization changed extracted page text')
        shutil.copyfile(pdf, pdf.with_suffix('.unnormalized.pdf'))
        shutil.copyfile(fixed, pdf)
    result = {'status': 'repaired-and-verified', 'method': 'qpdf JSON destination-tree recovery only',
              'qpdfVersion': subprocess.check_output(['qpdf', '--version'], text=True).splitlines()[0],
              'beforeSha256': hashlib.sha256(original).hexdigest(),
              'afterSha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
              'unchangedExtractedTextSha256': hashlib.sha256(text_before).hexdigest(),
              'changedDestinationObjects': len(patch), 'strictCheckExit': 0}
    pdf.with_suffix('.navigation-review.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
