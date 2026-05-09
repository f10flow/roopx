# Changelog

## v4.5.0 (2026-05-09) — Update by Claude

### 🆕 New Features
- **SimSwap 512** added to swap model choices (higher resolution identity transfer)
- **Quick Tips accordion** on Face Swap tab for first-time users
- **Google Drive auto-symlink** in Colab notebook — outputs saved directly to Drive
- **4 new UI themes** added (NoCrypt/miku, ParityError/Interstellar, gradio/ocean, gradio/glass, gradio/monochrome)
- **CRF slider extended** to 0–51 (was 0–100) matching FFmpeg standard

### 🎨 UI Improvements
- Complete CSS overhaul with modern gradient header, accent buttons, and smooth hover transitions
- Branded header with version badge
- Settings tab reorganized into clear sections (Server, Performance, Video Output, Actions)
- Better labels with helpful info text on all settings
- Styled scrollbars and slider thumbs
- Gallery item hover zoom effect

### ⚙️ Colab Notebook Improvements
- Replaced fragile manual clone/flush flow with smart **git pull --rebase** (updates if repo exists, clones fresh if not)
- Proper GPU & CUDA info printed at startup
- Drive sync via symlink so outputs land directly in Google Drive — no manual copy needed
- Dependency install split into logical cells with version pins for Colab compatibility
- `server_name: '0.0.0.0'` set in config so Gradio share tunnel works without extra flags

### 🐛 Fixes & Compatibility
- Updated `requirements.txt`: gradio 5.23.3, onnx 1.17.0, tqdm 4.67.1, pyyaml, fastapi, pydantic pinned
- `config_colab.yaml`: `launch_browser: false` prevents Colab crash on browser open attempt
- Settings tab: `clean_temp()` no longer returns values that mismatched component outputs

### 📁 Files Changed
| File | Change |
|------|--------|
| `roop/metadata.py` | Version bumped to 4.5.0 |
| `requirements.txt` | Updated package versions |
| `config_colab.yaml` | Colab-optimized defaults |
| `ui/main.py` | Modern CSS, branded header |
| `ui/tabs/faceswap_tab.py` | SimSwap 512 model, Quick Tips accordion |
| `ui/tabs/settings_tab.py` | Reorganized sections, more themes, better labels |
| `roop-floyd-colab.ipynb` | Full notebook rewrite with smart clone & Drive sync |
| `CHANGELOG.md` | This file |
