# Letterly

Local macOS email editor powered by Ollama and Qwen 2.5. Paste a draft, describe the recipient, choose a tone, length and language, then refine the result with short instructions.

Letterly preserves your vocabulary unless a word is incorrect or unclear. It supports eight interface languages, eight examples per language, manual editing, copying, and a floating refinement composer. Drafts are not saved or sent by the app. Inference uses Ollama on `127.0.0.1:11434`.

## Requirements

- macOS 14 or newer. The current prebuilt app is for Apple silicon; the build script also targets the architecture of the Mac running it.
- [Ollama](https://ollama.com/download/mac), running locally.
- Python 3 for model setup. Xcode Command Line Tools for building from source.

## Models

- Default: `qwen2.5:7b`, approximately 4.7 GB of weights.
- Faster option: `qwen2.5:3b`, approximately 1.9 GB of weights.

The original Ollama manifests, exact SHA-256 digests and model license texts are in `models/`. Model weights are not embedded in this source checkout. The installer downloads them and verifies the manifest against the version used by this app:

```sh
python3 scripts/setup-models.py        # Default 7B model
python3 scripts/setup-models.py --all  # Both models
```

If a model tag changes upstream, the installer stops with a version mismatch rather than silently accepting a different model. Use the original offline backup for that exact version. Existing local models can be checked without any download:

```sh
python3 scripts/setup-models.py --check --all
```

## Build and run

```sh
bash scripts/build.sh
open build/Letterly.app
```

The build creates the app and `dist/Letterly-mac-<architecture>.zip`. Move the app to `~/Applications` to find it through Spotlight. The build is locally signed, not Apple-notarized.

- **Control + Option + E**: open or hide the window while Letterly is running.
- **Command + Enter**: rewrite, or apply changes when typing in the refinement bubble.
- **Command + Q**: hide the window while keeping the menu-bar app running.
- **Quit Letterly completely** in the menu-bar menu: exit the app.

Reopen through Spotlight after a complete exit. The app does not show in the Dock. Review names, dates, facts and tone before sending any generated email.

## Test

With Node.js installed:

```sh
node tests/refinement.cjs
```

## Original model backup

Run this on the Mac containing the original models to produce offline archives split into 1.5 GB release assets:

```sh
python3 scripts/export-models.py
```

This copies several GB of model data into `dist/models/`; it does not upload anything. Upload the resulting parts and `SHA256SUMS` as release assets, alongside the app ZIP. To restore your own verified archive on another Mac, quit Ollama first, then:

```sh
cd path/to/downloaded/model-parts
shasum -a 256 -c SHA256SUMS
mkdir -p "$HOME/.ollama/models"
cat letterly-models.tar.part-* | tar -xf - -C "$HOME/.ollama/models"
```

Open Ollama, then run `setup-models.py --check --all`. If you use `OLLAMA_MODELS`, restore to that directory instead. Never commit model weights or personal Ollama data into the source repository. Model licenses are included in `models/licenses/`; the app source has no open-source license selected yet.
