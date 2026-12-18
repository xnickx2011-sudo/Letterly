#!/usr/bin/env python3
"""Export only the two pinned Letterly models into split offline release assets."""
import hashlib, json, os, tarfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
model_root = Path(os.environ.get('OLLAMA_MODELS', str(Path.home()/'.ollama/models')))
output = root/'dist/models'
output.mkdir(parents=True, exist_ok=True)
if any(output.iterdir()):
    raise SystemExit('dist/models must be empty; move the previous export before continuing.')
lock = json.loads((root/'models/models.lock.json').read_text())
files = {}
for model in lock['models']:
    family, tag = model['name'].split(':')
    relative = Path('manifests/registry.ollama.ai/library')/family/tag
    manifest = model_root/relative
    data = manifest.read_bytes()
    if hashlib.sha256(data).hexdigest() != model['manifest_sha256']:
        raise SystemExit('Model version mismatch: ' + model['name'])
    files[str(relative)] = manifest
    parsed = json.loads(data)
    for layer in [parsed['config'], *parsed['layers']]:
        digest = layer['digest']
        relative_blob = 'blobs/' + digest.replace(':', '-')
        path = model_root/relative_blob
        if path.stat().st_size != layer['size']:
            raise SystemExit('Incorrect blob size: ' + relative_blob)
        if relative_blob not in files:
            sha = hashlib.sha256()
            with path.open('rb') as stream:
                for block in iter(lambda: stream.read(8 * 1024 * 1024), b''):
                    sha.update(block)
            if sha.hexdigest() != digest.split(':')[1]:
                raise SystemExit('Corrupt blob: ' + relative_blob)
            files[relative_blob] = path
class SplitWriter:
    limit = 1_500_000_000
    def __init__(self):
        self.stream = None
        self.size = 0
        self.parts = []
    def write(self, data):
        total = len(data)
        while data:
            if self.stream is None or self.size == self.limit:
                if self.stream:
                    self.stream.close()
                path = output/f'letterly-models.tar.part-{len(self.parts):03d}'
                self.parts.append(path)
                self.stream = path.open('wb')
                self.size = 0
            block = data[:self.limit-self.size]
            self.stream.write(block)
            self.size += len(block)
            data = data[len(block):]
        return total
    def flush(self):
        if self.stream:
            self.stream.flush()
writer = SplitWriter()
try:
    with tarfile.open(fileobj=writer, mode='w|') as archive:
        for name, path in sorted(files.items()):
            archive.add(path, arcname=name, recursive=False)
finally:
    if writer.stream:
        writer.stream.close()
lines = []
for path in writer.parts:
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            sha.update(block)
    lines.append(f'{sha.hexdigest()}  {path.name}\n')
(output/'SHA256SUMS').write_text(''.join(lines))
print(f'Exported {len(writer.parts)} verified parts to {output}')
