[![make.fun competition](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?ref=w8dfntsk)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/lucaslml0/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?ref=w8dfntsk)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/lucaslml0/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?ref=w8dfntsk)

# One Image: A Friendly Robot Trying to Bake Bread

A tiny, flour-dusted kitchen robot proudly hoists a hilariously lopsided sourdough loaf — one clear comic beat, square 1024×1024.

## How the image was made

Generated with Cloudflare Workers AI FLUX.1 schnell from a Pixar-style concept-art prompt (tiny earnest robot, flour on face and belly, huge proud eyes, triumphantly holding a teardrop-lopsided sourdough loaf overhead, warm blurred bakery, no text). Six candidates were generated and viewed; the winner had the most clearly asymmetrical, sagging loaf, visible flour on the robot, and the proudest expression. `make_entry.py` center-crops/resizes it to exactly 1024×1024 and writes `entry.png` under the 1 MiB gate (quantizing only if needed).

## Run

```sh
node main.ts            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # or a chosen directory
```

`main.ts` copies the shipped `entry.png` beside it to `${MAKEFUN_OUTPUT_DIR:-/output}/entry.png`. Deterministic, no network, byte-identical on every run.

---

Built for [make.fun](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?ref=w8dfntsk).
