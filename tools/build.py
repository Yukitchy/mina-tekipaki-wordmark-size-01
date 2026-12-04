# 本番ロックアップ（アイコン案3＋ワードマーク案1・cut.py と同じ並べ方）を、ワードマークだけ倍率 K で作り直す。アイコンの高さ・間は不変
from PIL import Image
S = '/Users/yuki/mina-tekipaki-typelogo-01/'
K = [1.00, 1.15, 1.30, 1.50, 1.75]
def trim(im): return im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
ICON = trim(Image.open(S + 'assets/tekipaki-icon.png').convert('RGBA')); W = Image.open(S + 'out/1-word.png').convert('RGBA')
H = 400; ic = ICON.resize((round(ICON.width * H / ICON.height), H), Image.LANCZOS); gap = round(H * .14)
for i, k in enumerate(K, 1):
    wh = round(H * .46 * k); wd = W.resize((round(W.width * wh / W.height), wh), Image.LANCZOS)
    L = Image.new('RGBA', (ic.width + gap + wd.width, H)); L.alpha_composite(ic, (0, 0)); L.alpha_composite(wd, (ic.width + gap, (H - wh) // 2))
    L.save(f'lockup/{i}.png'); print(i, k, L.size)
assert Image.open('lockup/1.png').tobytes() == Image.open('/Users/yuki/mina-task-cockpit-01/live/logo/tekipaki-lockup-en-1204.png').convert('RGBA').tobytes(), '案1が本番と一致しない'
