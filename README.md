# Codex animation skills

Type `$ps2 grandma outruns the cops` in Codex and get a finished vertical animation. No footage, no editing app, and everything renders on your own computer.

![All the styles, looping: ps2, sims, roblox, anthropic, vox, low-poly, minecraft, zach-3d-films, kurzgesagt, dan-koe, stick-figure, map-route, breakdown, graph, minimalistic-graphics](docs/all-styles.gif)

## What changed in this fork

Based on [Artem Novitckii’s Claude animation skills](https://github.com/artemnovitckii/claude-animation-skills).

- **Codex** — `./install.sh` links skills into `~/.agents/skills/` and skips existing entries.
- **Italian** — Adds on-screen text, number formatting for `$graph` and narration with timed captions.

## Supported languages

Choose the language in your prompt. To switch, try `Rifai lo stesso video in italiano con la voce di Sara` or `Remake it in English with Michael’s voice`.

| Language | `$graph` number format | Kokoro voice examples |
|---|---|---|
| English | `en-US` (default) → 12,500 | Michael (`am_michael`, default) |
| Italian | `it-IT` → 12.500 | Sara (`if_sara`), Nicola (`im_nicola`) |

- **On-screen text** — You can request other languages too, depending on font support. In `$graph` specs, `"locale": "it-IT"` changes only the number format.
- **Narration and timed captions** — `$stick-figure` and `$zach-3d-films` support English and Italian. The voice controls pronunciation. Run `./install.sh --voice` once for both languages, including when upgrading from the English-only timing model.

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

## Install

You need macOS or Linux with **ffmpeg**, **Node.js 18+** and **Python 3.9+**.

```bash
brew install ffmpeg node        # if you don't have them
git clone https://github.com/osryde/codex-animation-skills.git ~/codex-animation-skills
cd ~/codex-animation-skills && ./install.sh
```

Open Codex in your project and type `$` to select a skill. If the new skills are missing, restart Codex.

- **Update:** `git pull && ./install.sh`
- **[Voice and captions](#supported-languages)** — `./install.sh --voice` needs Python 3.10–3.13 and downloads about 1 GB. Both run locally without an API key.
- **Windows:** `$zach-d-films` has its own PowerShell setup (`kit\setup.ps1`, see the "On Windows" section of its `SKILL.md`), and the older quick skills have been run from Git Bash. The rest is only tested on macOS and Linux.
- **Slow downloads:** if IPv6 stalls on your network, the setup switches to IPv4 by itself. `ANIM_IPV4=1 ./install.sh` forces it.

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
kit/setup.sh                    one-time setup
```

`install.sh` links every skill into `~/.agents/skills/` and runs the one-time setup. To add a quick skill, copy a folder like `skills/graph`, change `template.html` (read the spec from `const SPEC = __SPEC__`) and its `DEFAULTS` in `build.py`, then run `./install.sh` again.

</details>

## Community add-ons

- [castfig](https://github.com/BarakBurger/castfig) by BarakBurger gives `$stick-figure` more than one body: builds, outfits, hairstyles, beards, glasses, animals and pets, on top of the same rig. It loads after `chars.js` and changes nothing else. A 3D version for `$zach-d-films` comes with it.

## Credits

- [HyperFrames](https://github.com/heygen-com/hyperframes) by HeyGen renders the quick skills. [three.js](https://threejs.org) draws the 3D, [GSAP](https://gsap.com) drives the 2D animation and [Playwright](https://playwright.dev) runs the engines' headless Chrome. They are installed at setup, not included here.
- The free voice is [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) and the word timings come from NVIDIA's Parakeet through [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), both downloaded at setup.
- The fonts are Inter, Inter Tight, Poppins, JetBrains Mono, Montserrat, Pixelify Sans, Newsreader, Archivo Black and Lora, all under the SIL Open Font License 1.1 (see the `OFL-*.txt` files in `kit/fonts`).
- The map in `$vox` uses coastlines from [Natural Earth](https://www.naturalearthdata.com) and relief from NOAA's ETOPO1, both public domain.
- The skills are named after the looks they make. They aren't affiliated with or endorsed by Sony, Electronic Arts, Roblox Corporation, Anthropic, Vox Media, Mojang, Kurzgesagt, Dan Koe or Zack D. Films, and they include no game files, logos or footage from them.

Made by [Artem Novitckii](https://novitckii.com). MIT licensed.
