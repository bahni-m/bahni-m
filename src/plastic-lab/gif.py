"""Record heroA/heroB as GIFs (plays once, rests on the finished frame) + stacks as PNG. Output: out/"""
import pathlib, subprocess, tempfile, sys
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).parent.resolve(); OUT=H/'out'; OUT.mkdir(exist_ok=True)
FPS, SCALE = 15, 1.5
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    b=p.chromium.launch()
    for n in (sys.argv[1:] if sys.argv[1:]!=['-'] else []) or ['heroA','heroB']:
        for th in ['light','dark']:
            pg=b.new_page(viewport={'width':1200,'height':600},device_scale_factor=SCALE)
            pg.goto(f'file://{H}/{n}.html?theme={th}',wait_until='networkidle'); pg.wait_for_selector('body[data-ready]')
            end=pg.evaluate('window.T_END'); fr=pathlib.Path(tmp)/f'{n}-{th}'; fr.mkdir()
            N=int(FPS*end)+1
            for i in range(N):
                pg.evaluate(f'setT({i/FPS})'); pg.locator('#frame').screenshot(path=str(fr/f'{i:04d}.png'))
            pg.close()
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',str(fr/'%04d.png'),'-loop','-1',
              '-filter_complex','[0]split[a][b];[a]palettegen=stats_mode=full:max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle',
              str(OUT/f'{n}-{th}.gif')],check=True)
            print(n,th,N,'frames',(OUT/f'{n}-{th}.gif').stat().st_size//1024,'KB',flush=True)
    for n in ['stackA','stackB']:
        for th in ['light','dark']:
            pg=b.new_page(viewport={'width':1200,'height':270},device_scale_factor=2)
            pg.goto(f'file://{H}/{n}.html?theme={th}',wait_until='networkidle'); pg.wait_for_selector('body[data-ready]')
            pg.locator('#frame').screenshot(path=str(OUT/f'{n}-{th}.png')); pg.close()
            from PIL import Image; im=Image.open(OUT/f'{n}-{th}.png').convert('RGB'); im.quantize(256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).save(OUT/f'{n}-{th}.png',optimize=True)
            print(n,th,(OUT/f'{n}-{th}.png').stat().st_size//1024,'KB')
    b.close()
