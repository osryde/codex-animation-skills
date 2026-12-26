"""Generate one take from a reel's script.json with local Qwen3 VoiceDesign."""
import argparse
import json
import wave
from pathlib import Path
import mlx.core as mx
import numpy as np
from mlx_audio.tts.utils import load_model

MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-4bit"
VOICES = {
    "it-male": ("Italian", 9, "Young Italian man. Native Italian speaker, neutral Italian accent. Clear and crisp speech, catchy, upbeat, casual, speaks quickly with a natural smile. High quality recording."),
    "it-female": ("Italian", 123, "Native speaker of Italian from Rome, Italy. Young woman, 25, clear, relaxed and friendly, speaking fluent Italian at a lively pace. Natural everyday speech with a hint of amused curiosity. Clean close-mic audio."),
    "en-male": ("English", 9, "Young English-speaking man. Native speaker with a clear, neutral American accent. Crisp, upbeat, casual speech at a lively pace, with a natural smile. High quality recording."),
    "en-female": ("English", 123, "Young English-speaking woman. Native speaker with a clear, neutral American accent. Relaxed, friendly, curious delivery at a lively pace. Clean close-mic audio."),
}
VOICE_ALIASES = {"male": "it-male", "female": "it-female"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", choices=(*VOICES, *VOICE_ALIASES), default="male")
    parser.add_argument("--instruct", help="Voice and delivery description")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--out", type=Path, default=Path("audio/vo_qwen.wav"))
    args = parser.parse_args()
    try:
        lines = json.loads(Path("script.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not isinstance(lines, list) or not lines or not all(isinstance(s, str) and s.strip() for s in lines):
        parser.error("script.json must contain a non-empty list of sentences")
    if args.out.suffix.lower() != ".wav":
        parser.error("--out must be a WAV file")


    model = load_model(MODEL)
    language, seed, description = VOICES[VOICE_ALIASES.get(args.voice, args.voice)]
    mx.random.seed(seed if args.seed is None else args.seed)
    # A single generation keeps the designed speaker consistent across sentences.
    results = list(model.generate_voice_design(
        text=" ".join(lines), instruct=args.instruct or description, language=language,
    ))
    if not results:
        parser.error("Qwen generated no audio")
    samples = np.concatenate([np.asarray(r.audio).reshape(-1) for r in results])
    if not samples.size or not np.isfinite(samples).all() or not np.any(samples):
        parser.error("Qwen generated invalid audio")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    samples = samples / max(1, np.max(np.abs(samples)) / .97)
    with wave.open(str(args.out), "wb") as wav:
        wav.setparams((1, 2, model.sample_rate, 0, "NONE", "not compressed"))
        wav.writeframes((samples * 32767).astype("<i2").tobytes())
    print(f"{args.out}: {len(samples) / model.sample_rate:.2f}s")


if __name__ == "__main__":
    main()
