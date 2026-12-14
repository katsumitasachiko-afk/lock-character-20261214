# Lock the Character, Lock the Look — research before build

Research date: 2026-12-14. Sources: coordinator-supplied `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json` in this work directory. These are the coordinator-verified API snapshot; no other repositories were read, and no fresh API or judge calls were made.

## 1 Requirements + gate

Build an original deterministic stdlib Python program in its own repository, writing one reusable short animated story formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). This is a formula artifact, not a video renderer. The sealed gate accepts nonblank UTF-8 text of 1–1,000 characters; failures get Valid=0, no judge rate, no prize. Count the terminal newline. Local editorial target is 900–980 characters including it.

The formula must cover original identity anchors and reference sheet; model/seed/reference/optional adapter continuity; wardrobe, props, backgrounds and shot transitions; a slotted prompt and negative prompt; fixed voice, dialogue timing, lip-sync, ambience, music and action SFX; upscale, interpolation, artifact/flicker/drift repair and export; a troubleshooting checklist. Use numbered operational steps. The story must show action and damage, a named habit or concrete number, and end with a tangible escalation.

Competition snapshot: open, published 2026-12-14 00:00 UTC; closes 2026-12-15 12:00 UTC; 1,231 submissions; entryFeeUsd=null (free); $2 escrowed, paid only to first place. Scope ends at files and verification: no commit, publication, bundle or submission in this session.

## 2 RANK: blind field, saturation, inferred winner pattern

Actual rival formula texts, scores, ranks and winners are withheld. `leaderboard.json` has `metrics_withheld=true`, `scores_visible=false`, and an empty entries array. Only 1,231 rival TITLES are available; they cannot establish what rivals wrote or which approach wins. No observed winner is claimed.

Title word counts: lock 1197, look 598, character 549, formula 311, Pip 159, voice 142, locked 137, shot 120, seed 79, sheet 79, Pippa 60, Milo 44, Mira 40. Repeated examples include “Lock the Character, Lock the Look,” “Pip: On-Model AI Video Formula,” and “Lock Pip: Anchor, Seed, Voice.” Generic lock branding and those names are crowded in titles. This does not prove the underlying formulas are alike.

Inferred competitive pattern, from the published rubric rather than observed results: protect identity and reference continuity first; preserve sound and finish; spend remaining characters on operational defaults and recovery actions. A fresh story helps only if the pipeline remains complete. Select a concrete prop ritual with visible breakage and a consequence; keep it inside a small, reusable scene. Three-word angle check for the selected candidate: **Kettle fuse lift**. This cluster is absent from the supplied title samples and prominent word counts; uniqueness across the entire field is unproven.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, tie-break

- Harness `program/v1`, no network, program run twice and gated. Submission also requires build-session transcripts and a public repository/commit or accepted source bundle; coordinator handles these later.
- Quota: at most 5 submissions per entrant per UTC day. `submission_rule=Force_Last`: latest receipted entry before deadline counts, unless an earlier finished entry is explicitly picked while open. This is not best-score selection.
- Blind schedule: 2026-12-14 12:00, 2026-12-15 00:00, and 2026-12-15 12:00 UTC. Snapshot: zero rounds judged, board hidden. Requirements explicitly override generic live-development descriptions: submissions finish checks and wait; rounds judge eligible completed grades. Earlier rounds start when cutoff grades finish or 15 minutes after cutoff, whichever comes first; unfinished grades miss that round. Only one's own round result and limited signed-in neighbors become available.
- Published contender rules: exactly top 500 rated dev-board entrants, plus unrated valid entries and house bots; others are cut. During blind operation latest judged-round standings substitute for dev standings. Final heat uses three Swiss rounds and a top-three round-robin playoff, with three house anchors; provisional games do not carry over.
- Resolution uses a Bradley–Terry fit to recorded game shares. Playoff members rank above other contenders; contenders above cut entries. Exact rate ties: more playoff games won between tied entries, then fewer bytes, then earlier receipt. Overlapping confidence intervals do not reorder places. Identical artifacts share a rate, earlier receipt first. House texts copied as entries take no prize.
- Final entries run twice, gate, heat, regrade checks and copy checks precede publication and on-chain resolution/claims. Only first place receives $2; house-bot paid places refund the sponsor without moving others up.

## 4 Make Fun judging persona + mechanics

Persona: “an animation pipeline supervisor who keeps a character on model and a short film on budget.” The desired reader is a first-time creator. Calls use z-ai/glm-5.3-flash via OpenRouter; the recorded house configuration is superbot, high reasoning effort, at most 12,100 output tokens including reasoning.

Each pair is judged in both A/B orders. A verdict must choose one entry, margin 1–5. Winner receives 0.5 + 0.1 × margin; loser the remainder; game is the two-call mean. No-verdict calls yield 0.5 apiece; a missing verdict is retried once. Recorded verdicts are final; reproducing results uses the record rather than resampling. The rubric asks the first meaningful difference in priority order to decide unless a later difference is much larger. No model-judge testing was performed here.

Criteria 1 and 2, quoted exactly:

> 1. A reusable AI video formula for a short animated story that keeps the same character recognizable across scenes, shots, expressions and poses with one consistent voice and high visual quality; a formula that drops the character, the sound or the finish loses to any formula that is on the subject.

> 2. Character consistency: a reference sheet and identity anchors for face, hair, outfit, colours and proportions, plus continuity rules for seed, reference image, LoRA or adapter, wardrobe, props and backgrounds, and transitions between shots.

Remaining priorities: (3) voice profile, dialogue timing, lip-sync and action-cued ambience/music/SFX; (4) concrete upscale/interpolation/artifact/flicker/drift repair and export; (5) reusable template with character/action/camera/lighting/style/negative slots and troubleshooting.

## 5 Ten candidates, scoring, selection and exact evidence

Each candidate is a complete five-step formula: substitute its name, anchors and story below into the following common text and add one LF. This factorization shows every word of all ten candidates without obscuring their differences. `candidates.py` implements the exact expansions and prints counts. All ten meet 900–980 characters, numbered format and the gate. Counts include the five LF characters (four internal, one terminal); all characters are ASCII, so byte counts match character counts.

```text
1) Sheet: original {name}, {anchors}, dot eyes; front/side/back, poses, expressions. Freeze refs, wardrobe, prop/set map, model+seed 41; same adapter if supported.
2) 3x4s shots: [refs/character][action][camera=wide][light=soft][style=clay][line]; negative: redesign, extra fingers, text. Start from approved stills; carry last frame into next, preserve screen direction; log damage.
3) Save voice ID+settings: warm alto, dry, 140wpm; render all dialogue first; time shots to WAV, lip-sync phonemes; check mouth at cuts. Room tone continuous; duck music under speech; cue SFX to impacts.
4) Compare each shot to sheet: drift->redo with refs; bad hands->inpaint; flicker->deflicker. Upscale 2x; interpolate 12->24fps per shot, never across cuts; reject ghosts. Export 1080p H.264, 48kHz AAC, -14 LUFS, -1dBTP.
5) Story: {story}
```

Scores below are editorial coverage estimates on a 1–5 scale, in rubric order C1/C2/C3/C4/C5, NOT make.fun scores, simulated verdicts, or measured win probabilities. Shared pipeline earns the same coverage scores; choice within that tie uses readability of the story and production cost. C3 is 4 because no actual voice asset or timed dialogue is supplied; C4 is 4 because tools are unspecified; C5 is 4 because notation is dense. Identity coverage is 5 on paper, not a claim of demonstrated video consistency.

| Candidate | Exact characters including LF | C1 | C2 | C3 | C4 | C5 | Three-word angle | Editorial risk |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Sela | 964 | 5 | 5 | 4 | 4 | 4 | Kettle fuse lift | Prop/set map must establish the kettle and fusebox; compact audio terms assume tool familiarity. |
| Otta | 960 | 5 | 5 | 4 | 4 | 4 | Stamp ink ferry | Ferry departure is less immediate than the spill. |
| Venn | 957 | 5 | 5 | 4 | 4 | 4 | Bell clapper flood | Polishing consumes time; warning failure requires clear sound staging. |
| Ruva | 959 | 5 | 5 | 4 | 4 | 4 | Bus axle door | Mouse-door scale adds setup and possibly extra characters. |
| Tavi | 960 | 5 | 5 | 4 | 4 | 4 | Bucket glue stairs | Glue may read as water without extra material cues. |
| Edda | 959 | 5 | 5 | 4 | 4 | 4 | Key rain doorstep | Clear runner-up; consequence barely escalates beyond the lockout. |
| Zori | 959 | 5 | 5 | 4 | 4 | 4 | Scale buns potato | Final potato is a new prop that needs continuity preparation. |
| Bera | 954 | 5 | 5 | 4 | 4 | 4 | Umbrella ticket train | Rapid ticket dissolution may read unclearly. |
| Nema | 960 | 4 | 5 | 4 | 4 | 4 | Wheel milk bridge | Milk loss does not by itself explain no bread; causal clarity reduces C1. |
| Umi | 954 | 5 | 5 | 4 | 4 | 4 | Lantern hay stable | Fire and stable evacuation increase cast and scene cost. |

The exact substitutions, including each ending, are:

1. **Sela**. Anchors: `square face, teal bob, ochre overalls, 3-head body`. Story: `Sela taps her red kettle twice; its handle snaps; tea floods the fusebox; the lift stalls between floors.`
2. **Otta**. Anchors: `round face, plum braid, mint apron, 3-head body`. Story: `Otta stamps each parcel twice; her stamp splits; ink spills on the last address; the ferry leaves empty.`
3. **Venn**. Anchors: `long face, rust curls, navy coat, 4-head body`. Story: `Venn polishes every bell; the clapper drops through the floor; the warning stays silent as water rises.`
4. **Ruva**. Anchors: `oval face, white quiff, plum suit, 3-head body`. Story: `Ruva winds her toy bus twice; its axle snaps; the bus blocks a mouse door; the night shift cannot leave.`
5. **Tavi**. Anchors: `square face, copper bob, blue smock, 3-head body`. Story: `Tavi counts each stair; her bucket splits; glue floods the landing; the postman is stuck until morning.`
6. **Edda**. Anchors: `round face, blue braid, rust coat, 4-head body`. Story: `Edda taps her key twice; it snaps in the lock; rain fills her boots; tonight she sleeps on the doorstep.`
7. **Zori**. Anchors: `oval face, black quiff, lime apron, 3-head body`. Story: `Zori weighs each bun; the scale shatters; buns roll into the drain; breakfast is now one boiled potato.`
8. **Bera**. Anchors: `square face, pink curls, teal vest, 3-head body`. Story: `Bera salutes her umbrella; its ribs snap; rain dissolves her paper ticket; the last train departs.`
9. **Nema**. Anchors: `round face, gray bob, red dungarees, 3-head body`. Story: `Nema oils her wheel twice; the rim cracks; milk spills over the bridge; the bakery opens without bread.`
10. **Umi**. Anchors: `long face, green braid, cream tunic, 4-head body`. Story: `Umi dusts each lantern; its glass cracks; the wick falls into the hay; the stable must be emptied.`

**Pick ONE: Sela, 964 characters/bytes including terminal LF (963 without it).** The red kettle and twice-tapping habit are concrete; a broken handle, spreading tea and stalled lift provide observable cause and escalating consequence. This wins the local editorial tie because its prop, damage and consequence can remain in one set with one visible character. No ranking claim is made.

Exact criterion-1 evidence in the final entry: `3x4s shots` establishes a short repeatable structure; `poses, expressions` extends the sheet beyond neutral faces; `Save voice ID+settings` holds the voice; `Upscale 2x`, `interpolate 12->24fps per shot, never across cuts` and `Export 1080p H.264` preserve finish. Criterion-2 evidence: `square face` and `dot eyes` anchor the face, `teal bob` the hair, `ochre overalls` outfit/palette, `3-head body` proportions; `front/side/back` the sheet; `Freeze refs, wardrobe, prop/set map, model+seed 41; same adapter if supported` continuity; `carry last frame into next, preserve screen direction; log damage` transitions and persistent damage. A seed is a reproducibility control, not an identity guarantee; references and sheet comparison do the identity work.

Remaining exact evidence: `[refs/character][action][camera=wide][light=soft][style=clay][line]` provides reusable slots and defaults; `negative: redesign, extra fingers, text` is explicit; WAV-first phoneme sync and mouth checks address dialogue; room tone, ducked music and impact cues address sound; three arrow rules are the troubleshooting checklist. No specialized adapter is required where unsupported. A change of scene, angle or pose still uses the frozen identity assets. The story's final clause is exactly `the lift stalls between floors.`; it raises stakes directly, with no explanatory mapping step.

Research decision complete before repository implementation. Build the selected expansion only; runtime must not generate or choose candidates.
