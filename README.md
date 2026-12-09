# 润泽说 道可道之韩非子

《韩非子》五十五篇的四体分卷通释读本。一篇一格（HF001–HF055），六卷：

| 卷 | 名 | 格 | 体 |
| --- | --- | --- | --- |
| 卷一 | 主道与上书 | HF001–HF009 | 上书／论说／法度 |
| 卷二 | 危亡与孤愤 | HF010–HF019 | 论说 |
| 卷三 | 解老喻老与说林 | HF020–HF023 | 论说／事类 |
| 卷四 | 储说与心术 | HF024–HF035 | 论说／事类 |
| 卷五 | 难与辩 | HF036–HF048 | 辩难／法度 |
| 卷六 | 五蠹显学 | HF049–HF055 | 论说／法度 |

- 站点：https://q1z2q3-debug.github.io/daokedao-hanfeizi/
- 卷本页：https://q1z2q3-debug.github.io/daokedao-hanfeizi/book.html
- 体例：[`book/体例.md`](book/体例.md)

每格十四节：章旨、原文、校勘与句读、字义、今译、篇旨与结构、义理四论与反证、韩学之辨、名物与制度、时代之问、跨典、真伪与晚出、双卡、少年读。

双图各用一体：论说篇用「论式图」（HTML，按篇内论证次序分段）；事类篇（说林、储说、喻老）用「故事图」；难篇用「辩难图」；法度篇用「法式图」。图二「义理图」为手写 SVG，760×540，一句断语压底。

## 构建

```bash
python3 scripts/build_book.py     # book.html / index.html
python3 scripts/build_site.py     # docs/ch/*.html、fig/*.html、sitemap
python3 scripts/gate.py           # 门禁
```

一格一推：`python3 scripts/hf_publish.py --cid hf001 --ver 0.1.1 --name 初见秦 --duan … --slug … --acts 6`

## 授权

正文与图：CC BY-NC-SA 4.0；代码：MIT。见 `NOTICE.md`。
