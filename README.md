# Starjar Corner No. 27 — bunny-eared shopkeeper hangs the OPEN sign under shelves of bottled stars

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![make.fun](https://img.shields.io/badge/make.fun-Draw%20Your%20AI's%20Shopfront-purple)](https://make.fun/c/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

![Starjar Corner shopfront at dusk](shopfront.png)

**Selling point:** the building itself says what is sold — the whole arched
window is stacked floor-to-ceiling with glowing amber, teal and rose jars,
each one holding a single small star, so "bottled starlight" reads in one
look before you even reach the sign.

## The shop

- **Name on the sign:** STARJAR CORNER, in large cream capitals on a teal
  board, with a little jar-and-star crest above the lettering.
- **Number at the door:** a brass **27** plaque beside the round wooden door.
- **The keeper:** a tiny bunny-eared shopkeeper on a wooden stool, hanging
  the hand-painted **OPEN** sign as dusk falls.
- **The cat:** a ginger cat asleep on the window counter among the jars —
  every good corner shop has one, and this one guards the stock.
- **The light:** string bulbs along the teal-and-cream awning, lanterns,
  flower boxes and cobblestones, under a crescent moon.

## How it runs

`main.py` copies the finished 600×800 portrait drawing (`shopfront.png`)
to `/output/entry.png`:

```bash
python3 main.py
```

The image was generated with an image model from an original prompt (no
real brand, no real person), then resized to exactly 600×800 and
palette-quantised to stay well under the 1 MiB gate while keeping the sign,
the OPEN board and the door number crisp and readable.
