# アイコン（青い四角に白い車）を作る。python tools/make_icons.py で icon-192.png / icon-512.png ができる
from PIL import Image, ImageDraw
def make(size, path):
    s = size / 512
    im = Image.new('RGB', (size, size), (47, 102, 144))
    d = ImageDraw.Draw(im)
    W = (255, 255, 255)
    d.rounded_rectangle([96*s, 250*s, 416*s, 350*s], radius=34*s, fill=W)        # 車体
    d.polygon([(150*s, 252*s), (196*s, 176*s), (330*s, 176*s), (378*s, 252*s)], fill=W)  # 屋根
    d.polygon([(178*s, 246*s), (210*s, 196*s), (252*s, 196*s), (252*s, 246*s)], fill=(47, 102, 144))  # 窓
    d.polygon([(268*s, 246*s), (268*s, 196*s), (318*s, 196*s), (352*s, 246*s)], fill=(47, 102, 144))
    for cx in (176, 336):                                                          # タイヤ
        d.ellipse([(cx-44)*s, 310*s, (cx+44)*s, 398*s], fill=(31, 35, 40))
        d.ellipse([(cx-18)*s, 336*s, (cx+18)*s, 372*s], fill=(200, 205, 210))
    im.save(path)
make(192, 'icon-192.png'); make(512, 'icon-512.png')
