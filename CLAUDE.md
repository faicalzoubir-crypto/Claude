# Repository notes

## Videos (`videos/`)

- **Brand: always use `brand/BRAND.md`** (palette, rules, type, sound) and `brand/frame.md` for every video. It is the user's chosen brand: the colours of the Vespa slide film (dark `#0D1316` + hairline grid, amber `#F4A62A` highlight, mint `#93CDBB` objects, text `#E8EEEC` / `#93A4A7`). The user asked to remember these colours for branding.
- Narration voice so far: Kokoro `ff_siwis` (French) at normal speed.
- Darija voice-over (promo-cahier-ln): Higgsfield `text2speech_v2`, variant `minimax`, voices Yara (female) and Marcus (male). It was the clearest of the engines tested in Darija, but it leaves long pauses between words: `tools/hf_voice.py` shortens them.
- GSAP and fonts are vendored per project (`vendor/gsap.min.js`, `assets/fonts/`): the render browser here cannot reach CDNs.
