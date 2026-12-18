#!/usr/bin/env python3
"""Download the selected Ollama model and verify its exact manifest."""
import argparse, hashlib, json, os, shutil, subprocess
from pathlib import Path
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--all', action='store_true', help='Also install the faster 3B model')
parser.add_argument('--check', action='store_true', help='Verify installed models without downloading')
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
lock = json.loads((root/'models/models.lock.json').read_text())
model_root = Path(os.environ.get('OLLAMA_MODELS', str(Path.home()/'.ollama/models')))
cli = shutil.which('ollama')
if not args.check and not cli:
    raise SystemExit('Install Ollama from https://ollama.com/download/mac and open it first.')
for model in lock['models']:
    if model['name'] != lock['default'] and not args.all:
        continue
    if not args.check:
        subprocess.run([cli, 'pull', model['name']], check=True)
    family, tag = model['name'].split(':')
    manifest = model_root/'manifests/registry.ollama.ai/library'/family/tag
    if not manifest.exists() or hashlib.sha256(manifest.read_bytes()).hexdigest() != model['manifest_sha256']:
        raise SystemExit(f"{model['name']}: version mismatch or missing model. Use the original offline model backup for this exact version.")
    print(model['name'] + ': exact model manifest verified')
