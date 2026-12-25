#!/usr/bin/env python3
"""The icon's layers in the purples every Kikaron app shares, Social's (Daniel, 2026-12-26): plate, medium purple and
cream, day and night. Reads kikaron/icon/fg.png in its first colours and writes bg, bgnight, fg and fgnight.

    python3 kikaron/recolour.py    # once
"""
from pathlib import Path

import numpy as np
from PIL import Image

ICON = Path(__file__).resolve().parent / 'icon'
N = 1024
CREAM = (0xf0, 0xe8, 0xdc)
PLATE = {'': ((0x95, 0x59, 0xea), (0x5c, 0x28, 0xaf)), 'night': ((0x6f, 0x39, 0xbd), (0x3e, 0x16, 0x80))}
# back, middle and front card; the front one is the medium purple
CARDS = {'': ((0xa0, 0x78, 0xee), (0xb0, 0x8d, 0xf3), (0xc0, 0xa2, 0xf7)),
         'night': ((0x72, 0x4c, 0xc8), (0x82, 0x5c, 0xd5), (0x92, 0x6c, 0xe2))}
# the lightness each of the four was drawn in
AT = (138, 156, 163, 178, 186, 203, 226)

fg = np.asarray(Image.open(ICON / 'fg.png').convert('RGBA')).astype(float)
light = fg[..., 0] * .299 + fg[..., 1] * .587 + fg[..., 2] * .114
for when in ('', 'night'):
    t = np.linspace(0, 1, N)[:, None]
    plate = np.array(PLATE[when][0]) * (1 - t) + np.array(PLATE[when][1]) * t
    plate = np.repeat(plate[:, None], N, 1).round().astype('uint8')
    Image.fromarray(plate, 'RGB').save(ICON / f'bg{when}.png', optimize=True)
    b, m, f = CARDS[when]
    stops = (b, b, m, m, f, f, CREAM)
    rgb = np.dstack([np.interp(light, AT, [s[i] for s in stops]) for i in range(3)])
    # the shadow keeps its own colour
    keep = np.clip((light - 90) / (AT[0] - 90), 0, 1)[..., None]
    rgb = fg[..., :3] * (1 - keep) + rgb * keep
    out = np.dstack([rgb, fg[..., 3]]).round().astype('uint8')
    Image.fromarray(out, 'RGBA').save(ICON / f'fg{when}.png', optimize=True)
