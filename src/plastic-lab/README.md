# plastic-lab (profile graphics since Dec 2026)

`make.py` writes one HTML page per image (hero, stack, stats, CTA buttons, section headers; `?theme=light|dark`).
`gif.py` records the hero GIFs and the stack PNGs, `still.py` the other PNGs (Playwright + ffmpeg).
Direction B files are written as `heroB-*`, `stackB-*`, … and copied to `../../assets/` under the plain names.

Not in git (copy before rendering): `sapa/*.webp` (balloon renders from sapa.agency/img/balloon/),
`TSLLabSerif-Regular.woff2` (TSL pixel serif), `avatar.svg` and `rough.js` (from `../`).
`logos/` = official logos from the SVG Logos set (@iconify-json/logos); `px/` = TSL pixel icons.
