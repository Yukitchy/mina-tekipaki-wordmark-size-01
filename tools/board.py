# data.json（shot.js の実測）＋ shots/ → 見比べボード index.html
import json
D = json.load(open('data.json')); K = ['現状', '+15%', '+30%', '+50%', '+75%']
def note(r):
    s, p = r['sp'], r['pc']; n = []
    n.append(f"スマホ: ロゴ幅 {s['logoW']}px・更新日時までの間 {s['gap']}px")
    if s['gap'] < 24: n.append('⚠ 更新日時がロゴに詰まる。頭の左右の重さが崩れる')
    if s['searchOverLogo']: n.append(f"⚠ 検索欄を開くとロゴに {s['searchOverLogo']}px 被る（反映時に sp.css の検索欄幅 191px→{191 + s['logoW'] - 143}px も直す）")
    n.append(f"PC: ロゴ幅 {p['logoW']}px・頭の高さ {p['hdH']}px は不変")
    if not any(x.startswith('⚠') for x in n): n.append('崩れなし')
    return n
card = lambda r: f'''<section class="c{' rec' if r['n'] == 3 else ''}"><h2><b>案{r['n']}</b> ワードマーク {K[r['n'] - 1]}{'<em>ミナ推し</em>' if r['n'] == 3 else ''}</h2>
<ul>{''.join(f'<li class="{"w" if x.startswith("⚠") else ""}">{x}</li>' for x in note(r))}</ul>
<div class="g"><figure class="sp"><figcaption>スマホ 390px</figcaption><div class="two"><img src="shots/{r['n']}-sp.png" alt="案{r['n']} スマホ"><img src="shots/{r['n']}-sp-open.png" alt="案{r['n']} スマホ 検索を開いた時"></div><small>右=虫眼鏡を押した時</small></figure>
<figure class="pc"><figcaption>PC 1280px</figcaption><img src="shots/{r['n']}-pc.png" alt="案{r['n']} PC"></figure></div></section>'''
open('index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>tekipaki ワードマークの大きさ 5案</title><link rel="icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=swap" rel="stylesheet">
<style>:root{{--ink:#141414;--mute:#6b665e;--bg:#f2f0eb;--red:#d22}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:500 15px/1.7 "Noto Sans JP",sans-serif}}
main{{max-width:1120px;margin:0 auto;padding:40px 16px 80px}}h1{{font:900 26px/1.3 "Noto Sans JP";margin:0 0 8px}}.lead{{color:var(--mute);margin:0 0 32px}}
.c{{background:#fff;border:2px solid var(--ink);padding:20px;margin:0 0 24px}}.c.rec{{border-color:var(--red);box-shadow:6px 6px 0 var(--red)}}
h2{{font:700 18px/1.4 "Noto Sans JP";margin:0 0 8px;display:flex;gap:12px;align-items:center}}h2 b{{font-weight:900}}h2 em{{font:700 12px/1 "Noto Sans JP";font-style:normal;background:var(--red);color:#fff;padding:5px 8px}}
ul{{margin:0 0 16px;padding-left:20px;font-size:14px}}li.w{{color:var(--red);font-weight:700}}
.g{{display:grid;gap:20px}}.two{{display:grid;grid-template-columns:repeat(2,minmax(0,390px));gap:12px}}figure{{margin:0}}figcaption{{font:700 13px/1 "Noto Sans JP";color:var(--mute);margin:0 0 8px}}
figure img{{display:block;width:100%;height:auto;border:1px solid #d8d4cc;margin:0 0 6px}}small{{font-size:12px;color:var(--mute)}}
@media (max-width:760px){{.two{{grid-template-columns:1fr}}h1{{font-size:22px}}}}</style></head><body><main>
<h1>tekipaki ワードマークの大きさ 5案</h1><p class="lead">アイコンはそのまま、英字だけを段階的に大きくしました。本番コックピットのロゴだけ差し替えて撮っています（本番は未変更）。</p>
{''.join(card(r) for r in D)}</main></body></html>''')
