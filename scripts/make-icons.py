from PIL import Image, ImageDraw, ImageFont
import os
SIZES={"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
BG=(18,61,43); CREAM=(245,238,220); GOLD=(201,162,39)
def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()
def draw_logo(img, scale=1.0):
    d=ImageDraw.Draw(img); W,H=img.size
    # big R with caron
    f=font(int(H*0.52*scale)); t="Ř"
    bb=d.textbbox((0,0),t,font=f); d.text(((W-(bb[2]-bb[0]))/2-bb[0],H*0.08-bb[1]),t,font=f,fill=CREAM)
    f2=font(int(H*0.13*scale)); t2="ŘEMESLO"
    bb=d.textbbox((0,0),t2,font=f2); d.text(((W-(bb[2]-bb[0]))/2-bb[0],H*0.68-bb[1]),t2,font=f2,fill=GOLD)
    return img
for name,px in SIZES.items():
    folder=f"android/app/src/main/res/mipmap-{name}"; os.makedirs(folder,exist_ok=True)
    img=Image.new("RGB",(px,px),BG); draw_logo(img); img.save(f"{folder}/ic_launcher.png"); img.save(f"{folder}/ic_launcher_round.png")
    fg=Image.new("RGBA",(px,px),(0,0,0,0)); draw_logo(fg,0.72); fg.save(f"{folder}/ic_launcher_foreground.png")
# adaptive background color
vals="android/app/src/main/res/values"; os.makedirs(vals,exist_ok=True)
open(f"{vals}/ic_launcher_background.xml","w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#123D2B</color></resources>\n')
print("icons done")
