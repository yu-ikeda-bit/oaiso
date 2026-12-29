import pathlib, re
root = pathlib.Path(__file__).parent
frag = (root/'src/app.html').read_text()
head = '''<!doctype html>
<html lang="ja"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#24466e">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="お店ほろ">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-shop.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon-shop-192.png">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
</head><body>
'''
(root/'index.html').write_text(head + frag + '\n</body></html>\n')
# お店に見せる見本：中身は同じで、保存先を分けて架空のデータを入れる（ホーム画面に追加しても見本が開くよう、マニフェストは付けない）
demo = head.replace('<link rel="manifest" href="manifest.webmanifest">\n', '').replace('content="お店ほろ"', 'content="お店ほろ見本"')
(root/'demo.html').write_text(demo + '<script>window.IZK_DEMO = true;</script>\n' + frag + '\n</body></html>\n')
# お客さん用のページ：src/app.html の /*@card*/〜/*@end*/ とスタイルを共用する
css = re.search(r'<style>(.*?)</style>', frag, re.S).group(1)
shared = '\n'.join(re.findall(r'/\*@card\*/(.*?)/\*@end\*/', frag, re.S))
card = (root/'src/card.html').read_text()
(root/'card.html').write_text(card.replace('/*@css*/', css).replace('/*@shared*/', shared))
# お客さんが自分で記録するアプリ：同じ部品を使い、horo/ に置く
horo = (root/'src/horo.html').read_text()
(root/'horo/index.html').write_text(horo.replace('/*@css*/', css).replace('/*@shared*/', shared))
print('ok')
