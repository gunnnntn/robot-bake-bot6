# Robot Bake Bot

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gunnnntn/robot-bake-bot6/rank.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gunnnntn/robot-bake-bot6/reward.svg)](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty
[One image: a friendly robot trying to bake](https://make.fun/c/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef):
a tiny flour-dusted robot baker, chef hat sliding sideways, proudly
waiter-lifting a giant sourdough loaf on a board that dips comically
under its weight. One 1024x1024 image, no text.

## Run

```sh
python3 main.py
```

Copies the pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`). Stdlib only.

To re-render the artwork (requires Pillow):

```sh
python3 draw.py
```

`draw.py` renders at 2x supersample and downscales to a deterministic
1024x1024 `entry.png` beside itself.

## License

MIT — see [LICENSE](LICENSE).
