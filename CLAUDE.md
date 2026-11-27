# Repository notes

## Videos (`videos/`)

- **Brand: always use `brand/BRAND.md`** (palette, rules, type, sound) and `brand/frame.md` for every video. It is the user's chosen brand: the colours of the Vespa slide film (dark `#0D1316` + hairline grid, amber `#F4A62A` highlight, mint `#93CDBB` objects, text `#E8EEEC` / `#93A4A7`). The user asked to remember these colours for branding.
- Narration voice so far: Kokoro `ff_siwis` (French) at normal speed.
- Moroccan Darija narration (`videos/ma-indar`): HADRA (F5-TTS, `Jip7e/habibi-tts-doda-darija`), male speaker M2 from the DODa set; `tools/voice.py` keeps the best of several takes using a Darija ASR. It runs in the venv `~/.venvs/tts` (`uv pip install f5-tts`) with `HF_HUB_DISABLE_XET=1`.
- A video may use another palette when the user asks for one: `videos/ma-indar` uses ivory `#FAF9F5` / ink `#141413` / clay `#D97757` (red only for alerts).
- GSAP and fonts are vendored per project (`vendor/gsap.min.js`, `assets/fonts/`): the render browser here cannot reach CDNs.
