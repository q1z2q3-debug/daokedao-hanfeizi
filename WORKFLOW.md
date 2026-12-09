# 工作流

## 一格之序

1. 写母本 `book/XZnnn-卷n·篇名.md`（十四节；`{{story:xznnna|…|}}` 置于「原文」后，`{{fig:xznnnb-<slug>|…|}}` 置于末节后）。
2. 写 `/tmp/xznnna_data.py`（`DATA` 字典：title/sub/meta/acts/tl/after/howto/foot/kind/tlhead），ast 校验后插入 `scripts/build_story_xz.py` 的 `if __name__` 之前。
3. `python3 scripts/build_story_xz.py xznnna` 生成图一 HTML。
4. `gen_xz_fig.fig()` 生成图二 SVG → `cairosvg.svg2png(output_width=1140)` → 目检。
5. `python3 scripts/xz_publish.py --cid xznnn --ver 0.1.N --name … --duan … --slug … --acts N --note "要点；要点"`（内置 ascii/bundle/book/site/gate/layout/commit/push）。
6. 手改总站 `runze-daokedao/build.py`（ver／chars／extra 末条）→ build → commit → push。
7. 等 140–160 秒，curl 六类链接核 200（503 属传播滞后，复验）。

## 六类链接

`ch/xznnn.html`／`fig/xznnna.html`／`assets/fig/xznnnb-<slug>.svg`／raw `book/ascii/XZnnn.md`／`book.html`／总站 `books/hanfeizi.html`

## 自守之则

- 十四节齐，`grep -c '^## '` 必为 14。
- `gen_xz_fig.fig()` 的 `box2` 每项必须恰 3 元组；`lines` 恰 4 行。
- 「真伪与晚出」逐篇判断并标据，不凭印象。
- 被否之稿不销毁：撤出正式文档，另存标存疑。
