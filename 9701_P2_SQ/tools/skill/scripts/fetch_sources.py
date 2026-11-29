#!/usr/bin/env python3
"""Download or inspect an explicit, source-grounded PDF list. No guessed URLs."""
import argparse
import concurrent.futures
import hashlib
import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path
import fitz


def process(item, root, offline):
    record = dict(item)
    try:
        target = (root / item['path']).resolve()
        if not target.is_relative_to(root.resolve()):
            raise ValueError('Source path must stay inside --root')
        if not target.exists():
            if offline:
                raise FileNotFoundError(item['path'])
            if not item['url'].startswith(('https://', 'http://')):
                raise ValueError('Expected an HTTP(S) source URL')
            for attempt in range(3):
                try:
                    request = urllib.request.Request(item['url'], headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(request, timeout=30) as response:
                        data = response.read()
                    break
                except Exception:
                    if attempt == 2:
                        raise
            if not data.lstrip().startswith(b'%PDF-'):
                raise ValueError('Response is not a PDF')
            with fitz.open(stream=data, filetype='pdf') as doc:
                if not len(doc):
                    raise ValueError('Empty PDF')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        data = target.read_bytes()
        if not data.lstrip().startswith(b'%PDF-'):
            raise ValueError('Existing file is not a PDF')
        with fitz.open(target) as doc:
            front = doc[0].get_text()
            normal = re.sub(r'\s+', '', front).casefold()
            for token in item.get('expected_text', []):
                if re.sub(r'\s+', '', token).casefold() not in normal:
                    raise ValueError(f'Cover identity not confirmed: {token}')
            expected = item.get('sha256')
            digest = hashlib.sha256(data).hexdigest()
            if expected and expected != digest:
                raise ValueError('SHA-256 differs from expected original')
            record.update(status='ok', bytes=len(data), pages=len(doc), sha256=digest)
            text_path = root / 'extracted_text' / (Path(item['file_name']).stem + '.txt')
            text_path.parent.mkdir(parents=True, exist_ok=True)
            text_path.write_text('\n'.join(f'=== PDF PAGE {i+1} ===\n{p.get_text()}' for i, p in enumerate(doc)), encoding='utf-8')
    except Exception as error:
        record.update(status='failed', error=str(error))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', required=True, type=Path)
    parser.add_argument('--root', required=True, type=Path)
    parser.add_argument('--offline', action='store_true')
    args = parser.parse_args()
    sources = json.loads(args.sources.read_text(encoding='utf-8'))
    if len({s['file_name'] for s in sources}) != len(sources):
        raise ValueError('Duplicate source file_name')
    args.root.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(lambda item: process(item, args.root, args.offline), sources))
    result = {'checked_at': str(date.today()), 'count': len(results), 'files': results}
    path = args.root / 'download_manifest.json'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    failures = [r for r in results if r['status'] != 'ok']
    print(json.dumps({'manifest': str(path), 'ok': len(results)-len(failures), 'failed': failures}, ensure_ascii=False))
    return bool(failures)


if __name__ == '__main__':
    sys.exit(main())
