"""Write the researched Sela animation formula without network or dependencies."""

import os
from pathlib import Path


ENTRY = """1) Sheet: original Sela, square face, teal bob, ochre overalls, 3-head body, dot eyes; front/side/back, poses, expressions. Freeze refs, wardrobe, prop/set map, model+seed 41; same adapter if supported.
2) 3x4s shots: [refs/character][action][camera=wide][light=soft][style=clay][line]; negative: redesign, extra fingers, text. Start from approved stills; carry last frame into next, preserve screen direction; log damage.
3) Save voice ID+settings: warm alto, dry, 140wpm; render all dialogue first; time shots to WAV, lip-sync phonemes; check mouth at cuts. Room tone continuous; duck music under speech; cue SFX to impacts.
4) Compare each shot to sheet: drift->redo with refs; bad hands->inpaint; flicker->deflicker. Upscale 2x; interpolate 12->24fps per shot, never across cuts; reject ghosts. Export 1080p H.264, 48kHz AAC, -14 LUFS, -1dBTP.
5) Story: Sela taps her red kettle twice; its handle snaps; tea floods the fusebox; the lift stalls between floors."""


def main() -> None:
    payload = (ENTRY + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
