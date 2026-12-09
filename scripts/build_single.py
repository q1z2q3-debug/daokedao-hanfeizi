# -*- coding: utf-8 -*-
"""生成韩非子离线单文件全本 HTML：内联 55 格正文＋六卷卷末小结，零外链。"""
import json, re, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

meta = json.load(open('book/chapters.json', encoding='utf-8'))
ver = open('VERSION', encoding='utf-8').read().strip()

probe = open('docs/ch/hf001.html', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', probe, re.S).group(1)


def body(html):
    m = re.search(r'<div class="wrap">(.*?)\n<div class="foot">', html, re.S)
    t = m.group(1)
    t = re.sub(r'<a[^>]*>原图\s*↗?</a>', '', t)
    t = re.sub(r'href="(?!\#)[^"]*"', 'href="#"', t)
    return t.strip()


def md2html(md):
    """极简：标题 / 粗体 / 列表 / 表格 / 段落。"""
    out, i, lines = [], 0, md.split('\n')
    while i < len(lines):
        s = lines[i]
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|\s*-', lines[i + 1]):
            cells = [c.strip() for c in s.strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip('|').split('|')])
                i += 1
            out.append('<table><thead><tr>' + ''.join('<th>%s</th>' % c for c in cells) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in rows) + '</tbody></table>')
            continue
        if s.startswith('#'):
            n = len(s) - len(s.lstrip('#'))
            out.append('<h%d>%s</h%d>' % (n, s[n:].strip(), n))
        elif re.match(r'^\*\*.*\*\*$', s.strip()):
            out.append('<p class="lead">%s</p>' % s.strip().strip('*'))
        elif s.strip() == '':
            out.append('')
        else:
            out.append('<p>%s</p>' % s.strip())
        i += 1
    t = '\n'.join(out)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'（（', '（', t)
    return t


chapters = meta['chapters']
groups = []
for c in chapters:
    if not groups or groups[-1][0] != c['公']:
        groups.append([c['公'], []])
    groups[-1][1].append(c)

toc = ['<nav class="toc"><h1 class="title">润泽说 道可道之韩非子</h1>',
       '<p class="sub">全本离线版　v%s　六卷五十五格（并六卷卷末小结）</p>' % ver]
JUAN_CN = {'卷一': '一', '卷二': '二', '卷三': '三', '卷四': '四', '卷五': '五', '卷六': '六'}
for juan, cs in groups:
    toc.append('<h3>%s　%s 格</h3><ul>' % (juan, len(cs)))
    for c in cs:
        n = int(c['id'][2:])
        toc.append('<li>%03d　<a href="#hf%03d">%s</a></li>' % (n, n, c['章题'].split('·')[-1]))
    toc.append('</ul>')
toc.append('<p class="sub" style="margin-top:22px">全书 55 格 · 图一 55 张 · 图二 55 张 · 约 10.05 万汉字</p></nav>')

secs = []
for juan, cs in groups:
    for c in cs:
        n = int(c['id'][2:])
        html = open('docs/ch/' + c['page'].split('/')[-1], encoding='utf-8').read()
        secs.append('<section class="chap" id="hf%03d">%s</section>' % (n, body(html)))
    p = 'book/卷末小结-%s.md' % juan
    if os.path.exists(p):
        secs.append('<section class="chap summary" id="juan%s"><div class="wrap"><h1 class="chap-title">%s 卷末小结</h1>%s</div></section>'
                    % (JUAN_CN[juan], juan, md2html(open(p, encoding='utf-8').read())))

out = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之韩非子 · 全本离线版 v%s</title>
<meta name="author" content="润泽">
<style>
%s
.toc{max-width:780px;margin:0 auto;padding:40px 22px 24px;border-bottom:2px solid #DCD5C8}
.toc .sub{color:#7C6D5C;font-size:13px;letter-spacing:.08em}
.toc h3{margin:26px 0 6px}
.toc ul{list-style:none;padding:0;margin:0;columns:2;column-gap:28px}
.toc li{font-size:14px;line-height:1.9;color:#7C6D5C}
.chap{border-bottom:1px solid #E6E0D4;padding-top:8px}
.summary .wrap{padding-top:18px}
table{border-collapse:collapse;margin:18px 0;font-size:14.5px;line-height:1.8;width:100%%}
table th,table td{padding:8px 16px 8px 0;text-align:left;vertical-align:top;border-bottom:1px solid #E7E0D4}
table th{color:#994433;font-weight:600}
.foot{max-width:780px;margin:0 auto;padding:24px 22px 60px;color:#7C6D5C;font-size:12px}
body{overflow-x:hidden}html{overflow-x:hidden}
.toc,.chap,.foot{max-width:100%%}
</style>
</head>
<body>
%s
<main>
%s
</main>
<div class="foot">
<p>润泽说 道可道之韩非子　全本离线版　v%s　六卷五十五格</p>
<p>底本：王先慎《韩非子集解》（参校识典古籍、古诗文网、子夜星、国学典籍网诸通行本）</p>
<p>本文件为单文件自包含版，无任何外链；正文解读不用表格（卷末统计表除外）。</p>
</div>
</body>
</html>
""" % (ver, css, '\n'.join(toc), '\n'.join(secs), ver)

fn = 'dist/道可道之韩非子-v%s-全本离线.html' % ver
os.makedirs('dist', exist_ok=True)
open(fn, 'w', encoding='utf-8').write(out)
n = len(re.findall(r'<section class="chap', out))
print('%s　%d 字节　%d 节' % (fn, len(out.encode('utf-8')), n))
print('残留外链 http 数：', len(re.findall(r'src="http', out)))
