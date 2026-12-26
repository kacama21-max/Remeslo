from PIL import Image, ImageDraw, ImageFont
import os
SIZES={"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}
BG=(18,61,43); CREAM=(245,238,220); GOLD=(201,162,39)
def font(size):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p,size) if os.path.exists(p) else ImageFont.load_default()
def draw_logo(img, scale=1.0):
    d=ImageDraw.Draw(img); W,H=img.size
    f=font(int(H*0.40*scale)); t="Ř"
    f2=font(int(H*0.105*scale)); t2="ŘEMESLO"
    b1=d.textbbox((0,0),t,font=f); h1=b1[3]-b1[1]; w1=b1[2]-b1[0]
    b2=d.textbbox((0,0),t2,font=f2); h2=b2[3]-b2[1]; w2=b2[2]-b2[0]
    gap=int(H*0.05*scale); total=h1+gap+h2; y=(H-total)/2
    d.text(((W-w1)/2-b1[0], y-b1[1]), t, font=f, fill=CREAM)
    d.text(((W-w2)/2-b2[0], y+h1+gap-b2[1]), t2, font=f2, fill=GOLD)
    return img
for name,px in SIZES.items():
    folder=f"android/app/src/main/res/mipmap-{name}"; os.makedirs(folder,exist_ok=True)
    img=Image.new("RGB",(px,px),BG); draw_logo(img); img.save(f"{folder}/ic_launcher.png"); img.save(f"{folder}/ic_launcher_round.png")
    fg=Image.new("RGBA",(px,px),(0,0,0,0)); draw_logo(fg,0.72); fg.save(f"{folder}/ic_launcher_foreground.png")
vals="android/app/src/main/res/values"; os.makedirs(vals,exist_ok=True)
open(f"{vals}/ic_launcher_background.xml","w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#123D2B</color></resources>\n')
print("icons done")
