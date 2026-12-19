import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).parent.resolve(); OUT=H/'out'
items=[l.split() for l in (H/'extra.txt').read_text().splitlines()]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h in items:
        for th in ['light','dark']:
            pg=b.new_page(viewport={'width':int(w),'height':int(h)},device_scale_factor=2)
            pg.goto(f'file://{H}/{n}.html?theme={th}',wait_until='networkidle'); pg.wait_for_selector('body[data-ready]')
            f=OUT/f'{n}-{th}.png'; pg.locator('#frame').screenshot(path=str(f),omit_background=True); pg.close()
            im=Image.open(f); im.quantize(256,method=Image.Quantize.FASTOCTREE).save(f,optimize=True) if False else im.save(f,optimize=True)
    b.close()
print('ok')
