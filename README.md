# Cartoon Stickman Code

An original, code-drawn Thai animation skill by **Title Sutthiphat (NISIO)**.

- [Facebook: NISIO](https://web.facebook.com/profile.php?id=100090477260333)
- [YouTube: Title Sutthiphat](https://www.youtube.com/@ttSutthiphat)

Create narrated 1920x1080, 60 fps cartoon films with original stories, Thai subtitles, procedural sound and a reusable catalog of 2,401 assets across eight categories. The character catalog includes **nisio**, the presenter mascot.

## Install

Clone or download this repository into your Copilot skills folder:

```powershell
git clone https://github.com/sutthiphatchuenban/cartoon-stickman-code.git "$HOME\.agents\skills\cartoon-stickman-code"
cd "$HOME\.agents\skills\cartoon-stickman-code"
.\setup.ps1
```

Requires Windows, `uv`, and FFmpeg with `libass` and `librubberband`. Setup installs the isolated Python environment. PyThaiTTS is the default local voice, with Edge TTS as a voice-generation fallback; no API key is required. The MakHam model downloads on first use.

In Copilot Chat, ask to use `cartoon-stickman-code` to make a film. Read [`SKILL.md`](SKILL.md) for the complete workflow and [the visual catalog](catalog/index.md) to browse the assets.

## License

No license is currently specified. All rights remain with the author; making this repository public does not grant permission to reuse, modify, or redistribute its contents.
