# lock-character-20261214

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=badge&utm_campaign=lock-character-20261214)
[![Rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/katsumitasachiko-afk/lock-character-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=rank_badge&utm_campaign=lock-character-20261214)
[![Reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/katsumitasachiko-afk/lock-character-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=reward_badge&utm_campaign=lock-character-20261214)

A deterministic writer for a reusable five-step AI animation formula starring original character Sela: a square face, teal bob, ochre overalls, dot eyes and a three-head body. Frozen references, seed, wardrobe and set continuity support three short clay-style shots; a saved voice profile, WAV-first lip-sync, action-cued sound, repair checklist and export defaults complete the workflow. Its story ends: “Sela taps her red kettle twice; its handle snaps; tea floods the fusebox; the lift stalls between floors.” The program writes the formula; creators supply the animation and audio tools described by it.

Run with Python 3 (standard library only; no network):

```sh
python3 main.py
```

This creates `/output/entry.txt`. Override the destination when running locally:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Artifact specification: **964 UTF-8 characters and 964 bytes**, including four internal LF characters and exactly one terminal LF (963 characters before that terminal newline). The file is nonblank, ASCII-compatible UTF-8 and within the 1–1,000-character gate and the local 900–980-character target. Every run writes the same bytes and replaces the destination file.

See [RESEARCH.md](RESEARCH.md) for the supplied API evidence, blind-field limitations, all ten candidate formulas, editorial scores and selection. The `main.py` module documentation explains how each formula block supports the judge's character and continuity priorities; that explanation stays outside the emitted entry. MIT licensed. Repository files are prepared for coordinator review; commits and submission are handled separately.
