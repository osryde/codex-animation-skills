# Codex animation skills

Type `$ps2 grandma outruns the cops` in Codex and get a finished vertical animation. No footage, no editing app, and everything renders on your own computer.

![All the styles, looping: ps2, sims, roblox, anthropic, vox, low-poly, minecraft, zach-3d-films, kurzgesagt, dan-koe, stick-figure, map-route, breakdown, graph, minimalistic-graphics](docs/all-styles.gif)

[Install](#install) · [Try a skill](#try-a-skill) · [Kokoro](#kokoro) · [Qwen3-TTS](#qwen3-tts) · [Styles](#the-styles) · [Troubleshooting](#troubleshooting)

## What changed in this fork

This fork of [Artem Novitckii’s Claude animation skills](https://github.com/artemnovitckii/claude-animation-skills) adds native Codex installation, Italian on-screen text and number formatting, and English and Italian narration with timed captions. You can use Kokoro or, on Apple Silicon, Qwen3-TTS VoiceDesign.

## Install

### 1. Choose one setup

| Setup | What you get | Platform | Python |
|---|---|---|---|
| Standard | Silent animations | macOS or Linux | 3.9+ |
| [Kokoro](#kokoro) | Standard + English and Italian voices with timed captions | macOS or Linux | 3.10–3.13 |
| [Qwen3-TTS](#qwen3-tts) | Everything in Kokoro + customizable English and Italian voices | Apple Silicon Mac | Native arm64 3.11–3.13 |

Both voice engines run locally without an API key. Kokoro and the caption model download about 1 GB during setup. Qwen downloads another 2.2 GB the first time you generate speech.

### 2. Get the prerequisites and clone the repository

You need Git, FFmpeg, Node.js 18+ with npm, and Python from the table above. On macOS with Homebrew, Python 3.12 works for all three options.

```bash
brew install git ffmpeg node python@3.12
```

On Linux, install the same tools with your package manager and include Python's `venv` module. For Windows, see [platform notes](#platform-notes).

```bash
git clone https://github.com/osryde/codex-animation-skills.git ~/codex-animation-skills
cd ~/codex-animation-skills
```

### 3. Run the installer

From the repository folder, **run one command** for the setup you chose. You can upgrade later by running the command for a different setup.

**Standard** · Silent animations

```bash
./install.sh
```

**Kokoro** · Renderer, voices and captions

```bash
./install.sh --voice
```

**Qwen3-TTS** · Both speech engines and captions on Apple Silicon

```bash
./install.sh --qwen
```

Wait for `ready`. The installer links the skills into `~/.agents/skills/` and skips existing entries. Keep the repository in place so the links keep working.

## Try a skill

Open Codex in your project and type `$` to select a skill. Paste this prompt into Codex to check the renderer without downloading any voice models.

```text
$graph Show subscribers from january to april: 1200, 3400, 8900, 12500.
```

The final value should read **12.500**. For narration, use `$stick-figure` or `$zach-3d-films` (also available as `$zach-d-films`) and name the engine in your prompt.

## Supported languages

| Language | `$graph` number format | Kokoro | Qwen3-TTS in this fork |
|---|---|---|---|
| English | `en-US` (default) → 12,500 | Michael (`am_michael`, default) | `en-male` or `en-female` |
| Italian | `it-IT` → 12.500 | Sara (`if_sara`), Nicola (`im_nicola`) | `it-male` or `it-female` |

You can request on-screen text in other languages if the font supports them. In a `$graph` spec, `"locale": "it-IT"` changes only the number format.

### Qwen3-TTS

> Warning: This approach requires Apple Silicon ARM

Kokoro is the default speaker. Choose Qwen when you want to describe the speaker and delivery. The installer sets up MLX in `kit/.venv/qwen/`. The first take downloads the [4-bit VoiceDesign model](https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit) into the Hugging Face cache. Once cached, speech synthesis works offline.

```text
$stick-figure Create a quiz about optical illusions in English. Use Qwen with an English female voice, a curious tone, and a lively pace.
```

VoiceDesign generates a voice from a description. Listen for pronunciation, pacing and missing words before rendering. If you want another take, ask Codex to change the seed.


### Platform notes

On Windows, `$zach-d-films` has a [PowerShell setup](skills/zach-d-films/SKILL.md#on-windows) using `kit\setup.ps1`. Some older quick skills have also run under Git Bash. The Bash installer targets macOS and Linux.

## The styles

| Skill | What it makes | Try it with |
|---|---|---|
| `$ps2` **new** | A PlayStation-2-era game scene with a radar, wanted stars and MISSION PASSED | `grandma outruns the cops` |
| `$sims` **new** | A 2004 life-sim: cut-away house, floating crystal, need bars | `my Sim tries to make toast` |
| `$roblox` **new** | A blocky game-world story with one-word captions | `the floor is lava, at school` |
| `$anthropic` **new** | A quiet launch film: one locked horizon, whole worlds cutting around it | `every horizon humans have crossed` |
| `$vox` **new** | A paper-collage explainer: pop-up map, red yarn, highlighter | `why planes avoid Tibet` |
| `$low-poly` | PS1-era 3D with chunky pixels and wobbly edges | `the dog who waited at the station for 10 years` |
| `$minecraft` | A voxel build that puts itself together block by block | `build a tiny cottage block by block` |
| `$zach-3d-films` | A 3D cartoon "what if" explainer, timed to your voiceover (also `$zach-d-films`) | `could ancient armour stop an arrow?` |
| `$kurzgesagt` | Flat-vector space with glowing planets and label tags | `do all the planets fit between Earth and the Moon?` |
| `$dan-koe` | Black-and-white line art: one dot grows into a tree | `one choice, then the next` |
| `$stick-figure` | A stick-figure explainer with music and sound effects | `why did pirates wear eye patches?` |
| `$map-route` | A 3D city map with a route that draws itself | `home to the gym, 2.8 km` |
| `$breakdown` | A phone that comes apart, every part labelled | `my phone, every part labelled` |
| `$graph` | One line and one big number that counts up | `0 to 100K followers in 9 months` |
| `$minimalistic-graphics` | Hairline steps and one white dot | `every step feels small until you look back` |

## What to expect

- **Most skills are quick.** You get an mp4 (1080x1920, 30 fps, no sound) and a contact sheet with Instagram's safe area marked. The 2D ones render in about 10 seconds, the 3D ones in about 1.5 to 2.5 minutes.
- **The new five come with a kit of parts:** people, cars, rooms, worlds and paper, listed in each `SKILL.md`. Changing the words is quick. For your own story, Codex keeps the kit and writes a new scene, so plan on a few rounds.
- **`$stick-figure` and `$zach-3d-films` are full explainer reels** with a script, a voiceover and timed captions. Plan on a working session, not one command.

<details>
<summary>How it's built, and how to add your own</summary>

```
skills/<name>/SKILL.md          what Codex follows: steps, the spec, taste rules
skills/<name>/build.py          spec.json -> template.html -> HyperFrames -> mp4   (all the quick skills)
skills/<name>/template.html     the animation (GSAP, or three.js for the 3D ones)
skills/stick-figure/engine/     canvas engine, voice + timing tools, make.sh, and the pirate reel as the template
skills/zach-d-films/engine/     three.js engine (people, props, effects, renderer) and the armour short as the example
kit/anim.py                     shared: fill a template, render, snapshots, contact sheet
kit/words.py                    word timings for a voiceover (Parakeet, on your computer)
kit/tts_qwen.py                 VoiceDesign speech
kit/setup.sh                    one-time setup
```

`install.sh` links every skill into `~/.agents/skills/` and runs the one-time setup. To add a quick skill, copy a folder like `skills/graph`, change `template.html` (read the spec from `const SPEC = __SPEC__`) and its `DEFAULTS` in `build.py`, then run `./install.sh` again.

</details>

## Community add-ons

- [castfig](https://github.com/BarakBurger/castfig) by BarakBurger gives `$stick-figure` more than one body: builds, outfits, hairstyles, beards, glasses, animals and pets, on top of the same rig. It loads after `chars.js` and changes nothing else. A 3D version for `$zach-d-films` comes with it.

## Credits

- [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen renders the quick skills. [three.js](https://threejs.org) draws the 3D, [GSAP](https://gsap.com) drives the 2D animation and [Playwright](https://playwright.dev) runs the engines' headless Chrome. They are installed at setup, not included here.
- Local speech uses [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) or [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) through [MLX Audio](https://github.com/Blaizzy/mlx-audio). NVIDIA's Parakeet provides word timings through [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx).
- The fonts are Inter, Inter Tight, Poppins, JetBrains Mono, Montserrat, Pixelify Sans, Newsreader, Archivo Black and Lora, all under the SIL Open Font License 1.1 (see the `OFL-*.txt` files in `kit/fonts`).
- The map in `$vox` uses coastlines from [Natural Earth](https://www.naturalearthdata.com) and relief from NOAA's ETOPO1, both public domain.
- The skills are named after the looks they make. They aren't affiliated with or endorsed by Sony, Electronic Arts, Roblox Corporation, Anthropic, Vox Media, Mojang, Kurzgesagt, Dan Koe or Zack D. Films, and they include no game files, logos or footage from them.

Made by [Artem Novitckii](https://novitckii.com). MIT licensed.
