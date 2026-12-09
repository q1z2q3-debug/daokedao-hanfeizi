# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_hf.py            # 生成 DATA 里全部
      python3 scripts/build_story_hf.py hf012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · %(kind)s　XUNZI</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot, kind="故事图", tlhead="一线 · 本年前后"):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">%s</div><div class="tl-track">%s</div></div>' % (tlhead, t)) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(kind=kind, title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}


DATA["hf001a"] = dict(
    title="初见秦 · 三亡与一信",
    sub="HF001　卷一 主道与上书　上书体（论式图）｜上书人自称「臣」，以死自誓",
    meta=[("体", "上书（立誓—量敌—诊病—请见）"), ("段", "五层"), ("尺", "三亡 · 赏罚信 · 霸王名"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一立誓：把命押上去", when="开篇",
             ps=["臣闻：不知而言，不智；知而不言，不忠。",
                 "为人臣不忠，当死；言而不当，亦当死。",
                 "「愿悉言所闻，唯大王裁其罪」。",],
             dlg=[("上书人", "言而不当，亦当死。")],
             effect="<b>言</b>先认罚，话才可核；不认罚的建议，都是空话。",
             src="《韩非子·初见秦》首段"),
        dict(h="二量敌：三亡之尺", when="形势",
             ps=["天下北结燕、南连魏，连荆固齐，收韩而成从。",
                 "以乱攻治者亡，以邪攻正者亡，以逆攻顺者亡。",
                 "世有三亡，而天下得之。"],
             dlg=[("上书人", "臣窃笑之。")],
             effect="<b>尺</b>量人先量己：三亡之尺，转手也量秦。",
             src="《初见秦》量敌段"),
        dict(h="三诊病：赏罚不信", when="病根",
             ps=["白刃在前，斧锧在后，而却走不能死。",
                 "言赏则不与，言罚则不行。",
                 "赏罚不信，故士民不死也。"],
             dlg=[("上书人", "赏罚不信，故士民不死。")],
             effect="<b>信</b>不是人不怕死，是人算过账，知道拼了也白拼。",
             src="《初见秦》诊病段"),
        dict(h="四比照：秦民奋死而名不成", when="对照",
             ps=["秦出号令而行赏罚，有功无功相事。",
                 "闻战，顿足徒裼，犯白刃，蹈炉炭，断死于前者皆是也。",
                 "然而兵甲顿，士民病，蓄积索，田畴荒，霸王之名不成。"],
             dlg=[("上书人", "其谋臣皆不尽其忠也。")],
             effect="<b>空</b>功与名之间有一段空，空处正是谋臣不作为之所在。",
             src="《初见秦》比照段"),
        dict(h="五请见：以身为押", when="收束",
             ps=["臣昧死愿望见大王，言破天下之从。",
                 "一举而天下之从不破……大王斩臣以徇国。",
                 "以戒为王谋不忠者也。"],
             dlg=[("上书人", "斩臣以徇国。")],
             effect="<b>押</b>把身家押在结论上，才配谈「霸王之名」。",
             src="《初见秦》末段"),
        dict(h="反证：三亡之尺若只量人不量己", when="反证",
             ps=["若三亡只用来骂六国，则秦可安坐；而篇中又说秦兵顿、民病、仓虚。",
                 "若士民不死是民怯，则换民可也；而篇中谓赏不与、罚不行。",
                 "两反证立，则尺须一副、责须落在能改处。"],
             dlg=[("本书", "凡事先问「谁能改」，不问「谁该骂」。")],
             effect="<b>证</b>反证既立，上书之论才立得住。",
             src="本书按语"),
    ],
    tl=[("誓", "不知而言不智"), ("敌", "合纵成形"), ("病", "赏罚不信"),
        ("比", "秦民奋死"), ("空", "名不成"), ("押", "斩臣徇国")],
    tlhead="上书 · 五步",
    after="上书人先自誓（不忠当死、言不当亦当死）→量敌（天下合纵，三亡具）→诊病（赏罚不信，故士民不死）→比照（秦民奋死而霸王之名不成，谋臣不尽忠）→请见（以斩徇国为押）。",
    howto=["一读誓：先认罚再说话。",
           "二读尺：三亡量人量己。",
           "三读病：信不在口在账。",
           "四读空：功与名之间的空。",
           "五读押：结论须有担保。"],
    foot="本书按：本篇旧有「非韩非作」之说（称「臣」、与《史记》入秦之年不合），本书判为秦人或纵横家之上书、韩非未必手著，存其文而标其疑；「阴燕阳魏」取北／南读并标异说；「断死与断生」之「断」读为决。　润泽说 道可道之韩非子 · HF001",
    kind="论式图",
)

DATA["hf002a"] = dict(
    title="存韩 · 扞蔽与腹疾",
    sub="HF002　卷一 主道与上书　上书＋附驳（论式图）｜韩非上秦王，李斯驳于后",
    meta=[("体", "上书＋附驳（定位—算怨—转锋—附驳）"), ("层", "四层"),
          ("喻", "扞蔽／席荐 · 心腹之疾／木蠹"), ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一定位：屏障与垫席", when="开篇",
             ps=["韩事秦三十余年，出则为扞蔽，入则为席荐。",
                 "且夫韩入贡职，与郡县无异也。",
                 "对外当敌，对内承足——一句话把韩的用处说尽。"],
             dlg=[("韩非", "出则为扞蔽，入则为席荐。")],
             effect="<b>用</b>小国的价值，在于它替谁挡了风。",
             src="《韩非子·存韩》首段"),
        dict(h="二算怨：取地小而招怨大", when="算账",
             ps=["秦特出锐师取韩地，而随之怨悬于天下，功归于强秦。",
                 "取韩之地小，结天下之怨大。",
                 "此账一算，伐韩便是亏本。"],
             dlg=[("韩非", "功归于强秦，怨悬于天下。")],
             effect="<b>账</b>只算单项会赚，算总账才知亏。",
             src="《存韩》算怨段"),
        dict(h="三转锋：先打赵", when="真患",
             ps=["赵聚士卒，养从徒，欲赘天下之兵。",
                 "今释赵之患，而攘内臣之韩。",
                 "韩叛则魏应之，赵据齐以为援。"],
             dlg=[("韩非", "则天下明赵氏之计矣。")],
             effect="<b>锋</b>不是求「别打韩」，是求「先打赵」。",
             src="《存韩》转锋段"),
        dict(h="四附驳：心腹之疾", when="李斯驳",
             ps=["秦之有韩，若人之有心腹之疾也。",
                 "秦之有韩，譬如木之有蠹也。",
                 "韩之从秦，特为交耳，非有骨肉之亲也。"],
             dlg=[("李斯", "韩不可信也。")],
             effect="<b>位</b>同一块地，屏障在外，腹疾在内；位置一换，义全变。",
             src="《存韩》附李斯驳议"),
        dict(h="反证：两说并真", when="判",
             ps=["若屏障与腹疾不可同时成立，则二说必有一伪。",
                 "而韩在秦之腹内，随时可发——李氏之喻亦真。",
                 "二说并真，则所争不在真伪，在此时要什么。"],
             dlg=[("本书", "问此时要屏障，还是要除疾。")],
             effect="<b>并</b>不是谁说谎，是站位不同。",
             src="本书按语"),
    ],
    tl=[("位", "扞蔽席荐"), ("怨", "取地招怨"), ("赵", "真患在赵"),
        ("驳", "心腹之疾"), ("并", "二说并真"), ("决", "秦择除疾")],
    tlhead="一书一驳",
    after="韩非上书：韩为秦之扞蔽席荐、伐韩取地小而招怨大、真患在赵宜先伐赵；篇末附李斯驳议：秦之有韩如心腹之疾、木之有蠹，韩不可信；秦王采李斯之策，韩亡。",
    howto=["一读位：谁在替谁挡风。",
           "二读账：单项赚，总账亏。",
           "三读锋：话说到底指谁。",
           "四读驳：换个位置看同一件事。",
           "五读并：两说并真，才是实情。"],
    foot="本书按：本篇主体为韩非使秦上书，其后李斯驳议与秦王复诏为附录，不可混为一手；「韩事秦三十余年」之数策士多虚饰，存文不以年数定真伪。　润泽说 道可道之韩非子 · HF002",
    kind="论式图",
)

DATA["hf003a"] = dict(
    title="难言 · 十二面镜子",
    sub="HF003　卷一 主道与上书　上书体（论式图）｜十二组「……则见以为……」",
    meta=[("体", "上书（立题—十二镜—判语—四例）"), ("镜", "十二面"), ("判", "义理虽全，未必用"), ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一立题：两个「非」", when="开篇",
             ps=["臣非非难言也，所以难言者。",
                 "前「非」是人名，后「非」是否定。",
                 "不是要以言为难，是要说「言之所以难」。"],
             dlg=[("韩非", "臣非非难言也。")],
             effect="<b>题</b>一句之内，人名与否定并用，全书少有的机锋。",
             src="《韩非子·难言》首句"),
        dict(h="二十二镜：长处落在错的眼里", when="十二组",
             ps=["顺比滑泽，则见以为华而不实。",
                 "径省而不饰，则见以为刿而不辩。",
                 "以具数言，则见以为陋；道法往古，则见以为诵。"],
             dlg=[("韩非", "则见以为……")],
             effect="<b>镜</b>说得越用力，越容易被读成反面。",
             src="《难言》十二组"),
        dict(h="三判语：全，不等于用", when="收束",
             ps=["度量虽正，未必听也。",
                 "义理虽全，未必用也。",
                 "小者毁谤，大者死亡及身。"],
             dlg=[("韩非", "义理虽全，未必用也。")],
             effect="<b>隔</b>全与用之间，隔着时与人。",
             src="《难言》判语"),
        dict(h="四四例：忠谏而不用", when="史证",
             ps=["关龙逢谏桀而死。",
                 "苌弘谏周而归，比干谏纣而剖心。",
                 "伍子胥谏吴而鸱夷。"],
             dlg=[("韩非", "此皆忠谏而不用者也。")],
             effect="<b>证</b>不是吓人，是写真；话留下了，人没了。",
             src="《难言》末段"),
        dict(h="反证：若义理全则必用", when="反证",
             ps=["若义理全则必用，则四忠臣不当有。",
                 "而四人皆忠而死。",
                 "故「对」不是通行证。"],
             dlg=[("本书", "不可拿「我说得对」要求人必听。")],
             effect="<b>证</b>反证既立，判语才立得住。",
             src="本书按语"),
    ],
    tl=[("题", "两个非"), ("镜", "十二误读"), ("判", "未必用"),
        ("例", "四忠臣"), ("证", "对非通行证"), ("留", "话留下")],
    tlhead="难言 · 一线",
    after="韩非上书：言有十二种写法，便有十二种误读（华而不实、掘而不伦、虚而无用、刿而不辩、谮而不让、夸而无用、陋、谀上、诞、史、鄙、诵）；判语「度量虽正未必听，义理虽全未必用」；末举关龙逢、苌弘、比干、伍子胥四忠臣为证。",
    howto=["一读题：两个非。",
           "二读镜：长处为何被读反。",
           "三读判：全不等于用。",
           "四读例：话留下了。",
           "五读反证。"],
    foot="本书按：本篇为韩非上韩王之书，学界于其亲笔无异说；「臣非非难言」二非并用，他读则句意不通；十二组各本有十一组者，存十二标异。　润泽说 道可道之韩非子 · HF003",
    kind="论式图",
)

DATA["hf004a"] = dict(
    title="爱臣 · 四个必",
    sub="HF004　卷一 主道与上书　论说体（论式图）｜病—势—解—药四段",
    meta=[("体", "论说（四必—势差—解—药）"), ("必", "四条"), ("门", "私请／私情／擅兵／擅制"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一四必：从身到位", when="开篇",
             ps=["爱臣太亲，必危其身；人臣太贵，必易主位。",
                 "主妾无等，必危嫡子；兄弟不服，必危社稷。",
                 "四条，一条比一条往里走。"],
             dlg=[("韩非", "必危其身／必易主位／必危嫡子／必危社稷。")],
             effect="<b>分</b>亲近而无分限，亲近就成了把柄。",
             src="《韩非子·爱臣》首八句"),
        dict(h="二势差：百乘在其侧", when="势",
             ps=["千乘之君无备，必有百乘之臣在其侧。",
                 "万乘之君无备，必有千乘之家在其侧。",
                 "徙其民而倾其国，徙其威而倾其国。"],
             dlg=[("韩非", "是以奸臣蕃息，主道衰亡。")],
             effect="<b>势</b>患由势位之差，不关某人之心。",
             src="《爱臣》势差段"),
        dict(h="三开门：四门皆关", when="解",
             ps=["明君之蓄内也，不使私请。",
                 "任臣也，不使私情。",
                 "诸将不使擅兵，诸人不使擅制。"],
             dlg=[("韩非", "不使私请／不使私情。")],
             effect="<b>关</b>门一关，公才立；所恃者制度，非德行。",
             src="《爱臣》解段"),
        dict(h="四药：四件可操作", when="治法",
             ps=["适其时事以致财物。",
                 "论其税赋以均贫富，厚其爵禄以尽贤能。",
                 "重其刑罚以禁奸邪。"],
             dlg=[("韩非", "论其税赋以均贫富。")],
             effect="<b>药</b>治须落到可操作的四件，不落口号。",
             src="《爱臣》末段"),
        dict(h="反证：若患由人心", when="反证",
             ps=["若患由人心，则换人可解。",
                 "而篇中谓百乘之臣在其侧——患由势位。",
                 "故治势先于治人。"],
             dlg=[("本书", "病说得再准，若无「解」，便只是骂人。")],
             effect="<b>证</b>反证既立，治势之论立得住。",
             src="本书按语"),
    ],
    tl=[("必", "四必"), ("势", "百乘在侧"), ("门", "私请私情"),
        ("药", "四事"), ("证", "治势先治人"), ("分", "定分")],
    tlhead="爱臣 · 四步",
    after="爱臣太亲必危其身、人臣太贵必易主位、主妾无等必危嫡子、兄弟不服必危社稷；千乘之君无备必有百乘之臣在侧；解在不使私请、不使私情、不使擅兵擅制；药在时政、税赋、爵禄、刑罚四事。",
    howto=["一读必：从身到位。",
           "二读势：差即患源。",
           "三读门：四门皆关。",
           "四读药：四件抄下。",
           "五读反证。"],
    foot="本书按：本篇学界于亲笔无异说；「主妾」取「主妻与妾」读，「无等」方通；末段四事判为「结」非「伪」，韩非文法定式。　润泽说 道可道之韩非子 · HF004",
    kind="论式图",
)

DATA["hf005a"] = dict(
    title="主道 · 虚静与形名",
    sub="HF005　卷一 主道与上书　论说体（论式图）｜道—术—核—守四层，全文用韵",
    meta=[("体", "论说（立本—术—核—守）"), ("基", "形名参同"), ("术", "无见所欲"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一立本：虚静以待", when="开篇",
             ps=["道者，万物之始，是非之纪也。",
                 "虚静以待令，令名自命也，令事自定也。",
                 "虚则知实之情，静则知动者正。"],
             dlg=[("韩非", "虚静以待令。")],
             effect="<b>静</b>不抢先，名与事才按自己的理走。",
             src="《韩非子·主道》首段"),
        dict(h="二术：无见所欲", when="术",
             ps=["君无见其所欲，君见其所欲，臣自将雕琢。",
                 "君无见其意，君见其意，臣将自表异。",
                 "去好去恶，臣乃见素。"],
             dlg=[("韩非", "去好去恶，臣乃见素。")],
             effect="<b>藏</b>露即招伪；不露，是为求真。",
             src="《主道》术段"),
        dict(h="三核：形名参同", when="核",
             ps=["有言者自为名，有事者自为功。",
                 "形名参同，君乃无事焉。",
                 "明君之道，臣不得陈言而不当。"],
             dlg=[("韩非", "形名参同，君乃无事焉。")],
             effect="<b>参</b>说—做—成三样对得上，才是可核。",
             src="《主道》核段"),
        dict(h="四守：赏不苟罚不赦", when="守",
             ps=["行赏也，暖乎如时雨。",
                 "行罚也，畏乎如雷霆，神圣不能解也。",
                 "赏偷则功臣堕业，赦罚则奸臣为非。"],
             dlg=[("韩非", "无偷赏，无赦罚。")],
             effect="<b>信</b>信須两头：赏不苟给，罚不轻赦。",
             src="《主道》守段"),
        dict(h="反证：若虚静即无为", when="反证",
             ps=["若虚静即无事，则不当有赏罚如时雨雷霆。",
                 "而篇末赏罚分明。",
                 "故虚静者不抢先，非不办事。"],
             dlg=[("本书", "「无为」当读为「不妄为」。")],
             effect="<b>证</b>反证既立，主道才不落空谈。",
             src="本书按语"),
    ],
    tl=[("道", "万物之始"), ("静", "虚静以待"), ("术", "无见所欲"),
        ("核", "形名参同"), ("守", "赏罚两头"), ("无", "不妄为")],
    tlhead="主道 · 四层",
    after="道为万物之始、是非之纪；虚静以待，令名自命、令事自定；术在君无见其所欲、无见其意、去好去恶；核在形名参同、陈言不得而当；守在无偷赏无赦罚。",
    howto=["一读本：虚静。",
           "二读术：不露所欲。",
           "三读核：形名参同。",
           "四读守：赏罚两头。",
           "五读反证。"],
    foot="本书按：本篇为韩非代表作，全文用韵，学界于其亲笔无异说；「令名自命」之「令」取「使」读，「去旧去智」之「旧」取「旧例」读并标异说。　润泽说 道可道之韩非子 · HF005",
    kind="论式图",
)

DATA["hf006a"] = dict(
    title="有度 · 法不阿贵",
    sub="HF006　卷一 主道与上书　法度体（法式图）｜断强弱—立三则—禁二私—收一简",
    meta=[("体", "法度（法式图）"), ("骨", "奉法者强弱"), ("肉", "法不阿贵"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一断强弱", when="开篇",
             ps=["国无常强，无常弱。",
                 "奉法者强则国强，奉法者弱则国弱。",
                 "能去私曲就公法者，民安而国治。"],
             dlg=[("韩非", "强弱在奉法者。")],
             effect="<b>人</b>强弱不是命，是执法的人硬不硬。",
             src="《韩非子·有度》首段"),
        dict(h="二立三则", when="立则",
             ps=["法不阿贵，绳不挠曲。",
                 "智者弗能辞，勇者弗敢争。",
                 "刑过不避大臣，赏善不遗匹夫。"],
             dlg=[("韩非", "法不阿贵，绳不挠曲。")],
             effect="<b>一</b>法对谁都一样，才叫法。",
             src="《有度》立则段"),
        dict(h="三禁二私", when="塞漏",
             ps=["不游意于法之外。",
                 "不为惠于法之内。",
                 "动无非法。"],
             dlg=[("韩非", "法外不打主意，法内不做人情。")],
             effect="<b>关</b>绕过法不行，法里塞私也不行。",
             src="《有度》禁私段"),
        dict(h="四收一简", when="收",
             ps=["巧匠目意中绳，必先以规矩为度。",
                 "上智捷举中事，必以先王之法为比。",
                 "故曰：法省而不侵。"],
             dlg=[("韩非", "法省而不侵。")],
             effect="<b>简</b>法要少，但界线不许踩。",
             src="《有度》收段"),
        dict(h="反证：若法可阿贵", when="反证",
             ps=["若法可向权贵弯腰。",
                 "则刑过不避大臣一句为虚言。",
                 "而篇中两句并列，阿贵即法亡。"],
             dlg=[("本书", "一人特权，全法皆废。")],
             effect="<b>证</b>护法须从最难的一人护起。",
             src="本书按语"),
    ],
    tl=[("断", "国无常强弱"), ("则", "法不阿贵"), ("禁", "不游意不惠"),
        ("简", "法省而不侵"), ("令", "刑过不避大臣"), ("一", "法对谁都一样")],
    tlhead="有度 · 四层",
    after="国无常强无常弱，在奉法者强弱；立三则：法不阿贵、绳不挠曲、刑过不避大臣赏善不遗匹夫；禁二私：不游意法外、不为惠法内；收于法省而不侵。",
    howto=["一读断：强弱在人。",
           "二读则：法不阿贵。",
           "三读禁：两面关。",
           "四读简：少而清。",
           "五读反证。"],
    foot="本书按：本篇学界于韩非亲笔无异说；「绌羡齐非」取「黜退多余、齐一非正」读，标异说；「目意中绳」之「意」读为「臆」。　润泽说 道可道之韩非子 · HF006",
    kind="法式图",
)

DATA["hf007a"] = dict(
    title="二柄 · 刑与德",
    sub="HF007　卷一 主道与上书　法度体（法式图）｜立柄—失柄—喻柄—证柄",
    meta=[("体", "法度（法式图）"), ("柄", "刑与德"), ("患", "威利出于臣"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一立柄", when="开篇",
             ps=["明主之所导制其臣者，二柄而已矣。",
                 "二柄者，刑、德也。",
                 "杀戮之谓刑，庆赏之谓德。"],
             dlg=[("韩非", "二柄者，刑德也。")],
             effect="<b>柄</b>刀在谁手不算数，柄在谁手才算。",
             src="《韩非子·二柄》首段"),
        dict(h="二失柄", when="失",
             ps=["奸臣所恶，则以威罚之；所爱，则以赏赏之。",
                 "赏罚之威利不出于己。",
                 "一国之人畏其臣而易其君。"],
             dlg=[("韩非", "此人主失刑德之患也。")],
             effect="<b>代</b>威利一出走，人心就跟着走。",
             src="《二柄》失柄段"),
        dict(h="三喻柄", when="喻",
             ps=["虎之所以能服狗者，皮爪牙也。",
                 "使虎释其爪牙而使狗用之。",
                 "则虎反服于狗矣。"],
             dlg=[("韩非", "君反制于臣矣。")],
             effect="<b>爪</b>不是虎不凶，是爪牙不在它身上。",
             src="《二柄》虎喻段"),
        dict(h="四证柄", when="证",
             ps=["越王好勇而民多轻死。",
                 "楚灵王好细腰而国中多饿人。",
                 "上所好，下必甚。"],
             dlg=[("本书", "好恶也是一柄。")],
             effect="<b>上</b>不露所欲，正是护柄。",
             src="《二柄》史证段"),
        dict(h="反证：若柄可借", when="反证",
             ps=["若威权可借，虎释爪牙仍能服狗。",
                 "而篇中谓反服于狗。",
                 "故借出去的不是刀，是手。"],
             dlg=[("本书", "可授权，不可授柄。")],
             effect="<b>证</b>授权给事，授柄给判。",
             src="本书按语"),
    ],
    tl=[("柄", "刑与德"), ("失", "威利出臣"), ("喻", "虎释爪牙"),
        ("证", "上所好下必甚"), ("留", "判须在手"), ("戒", "授权非授柄")],
    tlhead="二柄 · 四层",
    after="二柄者刑德：杀戮为刑，庆赏为德；奸臣以威罚、以赏赏，威利不出于己则人畏其臣而易其君；虎释爪牙则反服于狗；越王好勇、楚灵好细腰，上所好下必甚。",
    howto=["一读立：二柄。",
           "二读失：威利出走。",
           "三读喻：爪牙。",
           "四读证：上好下甚。",
           "五读反证。"],
    foot="本书按：本篇为韩非亲笔；「所恶则以威之」句有脱字，据文义补「罚」「赏」二字；越王所指存两说。　润泽说 道可道之韩非子 · HF007",
    kind="法式图",
)

DATA["hf008a"] = dict(
    title="扬权 · 一家二贵",
    sub="HF008　卷一 主道与上书　论说体（论式图）｜去泰—执要—六不同—二贵之戒",
    meta=[("体", "论说（韵语）"), ("骨", "要在中央"), ("戒", "一家二贵"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一去泰", when="开篇",
             ps=["天有大命，人有大命。",
                 "厚酒肥肉，甘口而疾形。",
                 "故去甚去泰，身乃无害。"],
             dlg=[("韩非", "去甚去泰，身乃无害。")],
             effect="<b>度</b>先讲分寸，再讲权。",
             src="《韩非子·扬权》首段"),
        dict(h="二执要", when="要",
             ps=["权不欲见，素无为也。",
                 "事在四方，要在中央。",
                 "圣人执要，四方来效。"],
             dlg=[("韩非", "事在四方，要在中央。")],
             effect="<b>枢</b>事分出去，要留下来。",
             src="《扬权》执要段"),
        dict(h="三六不同", when="界",
             ps=["道不同于万物，德不同于阴阳。",
                 "衡不同于轻重，绳不同于出入。",
                 "君不同于群臣。"],
             dlg=[("韩非", "凡此六者，道之出也。")],
             effect="<b>位</b>不同不是骄傲，是分工。",
             src="《扬权》六不同段"),
        dict(h="四二贵之戒", when="戒",
             ps=["一家二贵，事乃无功。",
                 "夫妻持政，子无适从。",
                 "上下一日百战。"],
             dlg=[("韩非", "下匿其私，上操度量。")],
             effect="<b>战</b>君臣之间天天在打，不可避免。",
             src="《扬权》二贵段"),
        dict(h="反证：若一切归中央", when="反证",
             ps=["若一切归中央，则不当说事在四方。",
                 "若一切归四方，则不当说要归中央。",
                 "其分在事与要，不在多与少。"],
             dlg=[("本书", "分事不分要。")],
             effect="<b>证</b>分权之要在「分什么」。",
             src="本书按语"),
    ],
    tl=[("泰", "去甚去泰"), ("要", "执要居中"), ("界", "六不同"),
        ("戒", "一家二贵"), ("战", "一日百战"), ("分", "分事不分要")],
    tlhead="扬权 · 四层",
    after="去甚去泰身乃无害；权不欲见素无为；事在四方要在中央；六不同见君与群臣之别；一家二贵事乃无功，上下一日百战。",
    howto=["一读去泰。",
           "二读执要。",
           "三读六不同。",
           "四读二贵。",
           "五读反证。"],
    foot="本书按：本篇为韩非亲笔，全文多四言韵；「扬权」一作「扬榷」，取「举要」读；「一栖两雄」句生僻字各本不一，存异文，断语改取「一家二贵」。　润泽说 道可道之韩非子 · HF008",
    kind="论式图",
)

DATA["hf009a"] = dict(
    title="八奸 · 八条路",
    sub="HF009　卷一 主道与上书　论说体（论式图）｜内四路—外四路—总断—对治",
    meta=[("体", "论说"), ("数", "八术"), ("势", "借身边之势"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一总列八术", when="总",
             ps=["凡人臣之所道成奸者有八术。",
                 "一曰同床，二曰在旁，三曰父兄，四曰养殃。",
                 "五曰民萌，六曰流行，七曰威强，八曰四方。"],
             dlg=[("韩非", "八术者，八条路也。")],
             effect="<b>路</b>八奸不是八个人，是八条门。",
             src="《韩非子·八奸》首段"),
        dict(h="二内四路", when="内",
             ps=["同床：托于燕处之乐，乘醉饱之时。",
                 "在旁：未命而唯唯，未使而诺诺。",
                 "父兄：尽力毕议，则人主必听。"],
             dlg=[("韩非", "近处之门，最难设栏。")],
             effect="<b>近</b>越近的路越不好防。",
             src="《八奸》内四路段"),
        dict(h="三外四路", when="外",
             ps=["养殃：尽民力以美宫室，重赋敛以饰狗马。",
                 "民萌：散公财以说民人，行小惠以取百姓。",
                 "流行：求辩士，养能说者，以语其私。"],
             dlg=[("韩非", "从其所欲，而树私利其间。")],
             effect="<b>瘾</b>养殃不送礼，它替你养瘾。",
             src="《八奸》外四路段"),
        dict(h="四威强四方", when="险",
             ps=["聚带剑之客，养必死之士以彰其威。",
                 "明为己者必利，不为己者必死。",
                 "重赋敛尽府库，虚其国以事大国。"],
             dlg=[("韩非", "此两路见，已是危局。")],
             effect="<b>危</b>前六不成，则用兵与外势。",
             src="《八奸》威强四方段"),
        dict(h="反证：若八奸是人品", when="反证",
             ps=["若八奸只是人品，换人即可。",
                 "而八条各有其门。",
                 "换人不换门，门仍在。"],
             dlg=[("本书", "治奸须治路。")],
             effect="<b>证</b>查路线，比查人有效。",
             src="本书按语"),
    ],
    tl=[("床", "同床枕席"), ("旁", "在旁近侍"), ("兄", "父兄宗室"),
        ("殃", "养殃养瘾"), ("萌", "民萌买誉"), ("外", "威强四方")],
    tlhead="八奸 · 四内四外",
    after="八术：同床、在旁、父兄、养殃、民萌、流行、威强、四方；内四路近，外四路远；手法一样：借你身边的东西办他的事；威强与四方见，已是危局。",
    howto=["一读总列。",
           "二读内四路。",
           "三读外四路。",
           "四读威强四方。",
           "五读反证。"],
    foot="本书按：本篇为韩非亲笔，八术与《内储说下·六微》《备内》互见；「流行」取「游说流传」读，「民萌」之「萌」读为「氓」，均标异说。　润泽说 道可道之韩非子 · HF009",
    kind="论式图",
)

DATA["hf010a"] = dict(
    title="十过 · 行小忠",
    sub="HF010　卷二 危亡与孤愤　事类体（故事图）｜十过纲目—鄢陵进酒—假道伐虢",
    meta=[("体", "事类（故事图）"), ("目", "十过"), ("首", "小忠贼大忠"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一总列十过", when="纲",
             ps=["一曰行小忠，则大忠之贼也。",
                 "二曰顾小利，则大利之残也。",
                 "十曰国小无礼，不用谏臣，则绝世之势也。"],
             dlg=[("韩非", "十过者，十样本可避而不避。")],
             effect="<b>目</b>十过可当手册查，一条一目。",
             src="《韩非子·十过》首段"),
        dict(h="二鄢陵进酒", when="事一",
             ps=["楚共王与晋厉公战于鄢陵，共王伤其目。",
                 "子反渴而求饮，竖谷阳奉卮酒而进之。",
                 "子反受而饮之，嗜酒甘之，弗能绝口而醉。"],
             dlg=[("谷阳", "非也（此非酒）。")],
             effect="<b>酒</b>好心一杯酒，断送了司马。",
             src="《十过》行小忠段"),
        dict(h="三斩子反", when="果",
             ps=["共王欲复战，召子反，子反辞以心疾。",
                 "共王自往，入其幄，闻酒臭而还。",
                 "罢师而去之，斩司马子反以为大戮。"],
             dlg=[("共王", "是亡荆国之社稷而不恤吾众也。")],
             effect="<b>戮</b>实心忠爱之，适足以杀之。",
             src="《十过》行小忠段末"),
        dict(h="四假道伐虢", when="事二",
             ps=["晋献公欲假道于虞以伐虢。",
                 "荀息请以垂棘之璧、屈产之乘赂虞公。",
                 "宫之奇谏：虞之有虢，如车之有辅。"],
             dlg=[("宫之奇", "虢朝亡而虞夕从之矣。")],
             effect="<b>辅</b>拆了邻国的屏障，就是拆自己的。",
             src="《十过》顾小利段"),
        dict(h="五操璧牵马", when="果",
             ps=["虞公弗听，遂假之道。",
                 "荀息伐虢克之，还反伐虞，又克之。",
                 "献公曰：璧则犹是也，虽马齿亦益长矣。"],
             dlg=[("献公", "璧则犹是也。")],
             effect="<b>齿</b>一句闲话，写尽贪者之得。",
             src="《十过》顾小利段末"),
    ],
    tl=[("忠", "小忠贼大忠"), ("利", "小利残大利"), ("僻", "行僻亡身"),
        ("音", "好五音穷身"), ("贪", "贪愎灭国"), ("礼", "国小无礼绝世")],
    tlhead="十过 · 首尾",
    after="十过首条为行小忠则大忠之贼：谷阳进酒，实心忠爱，适足以杀子反；次条为顾小利则大利之残：虞公假道，虢亡虞随亡，璧犹是而马齿益长。",
    howto=["一读纲目十条。",
           "二读鄢陵之事。",
           "三读假道之事。",
           "四看两事之果。",
           "五问：谏臣在否。"],
    foot="本书按：本篇为韩非亲笔，体例为纲目加事证；「行僻自用」之「僻」一作「辟」，通；「内不量力」条旧注或系韩宜阳之战，存其事不强指年。　润泽说 道可道之韩非子 · HF010",
    kind="故事图",
)

DATA["hf011a"] = dict(
    title="孤愤 · 不两存",
    sub="HF011　卷二 危亡与孤愤　论说体（论式图）｜立人—立敌—立势—立断",
    meta=[("体", "论说"), ("人", "智法之士"), ("敌", "当涂之人"),
          ("底本", "王先慎《韩非子集解》")],
    acts=[
        dict(h="一立人", when="士",
             ps=["智术之士，必远见而明察。",
                 "不明察，不能烛私。",
                 "能法之士，必强毅而劲直。"],
             dlg=[("韩非", "不劲直，不能矫奸。")],
             effect="<b>照</b>烛私不是抓，是照出来。",
             src="《韩非子·孤愤》首段"),
        dict(h="二立敌", when="重人",
             ps=["无令而擅为，亏法以利私。",
                 "耗国以便家。",
                 "力能得其君，此所为重人也。"],
             dlg=[("韩非", "此四句，是一张识人表。")],
             effect="<b>挟</b>重不在位高，在能替君做主。",
             src="《孤愤》重人段"),
        dict(h="三立势", when="四助",
             ps=["当涂之人擅事要，则外内为之用矣。",
                 "诸侯为之讼，群臣为之用。",
                 "左右为之匿，学士为之谈。"],
             dlg=[("韩非", "此四助者，邪臣之所以自饰也。")],
             effect="<b>网</b>权力不靠一个人，靠一张网。",
             src="《孤愤》四助段"),
        dict(h="四立断", when="断",
             ps=["故智术能法之士用，则贵重之臣在绳之外。",
                 "是智法之士与当涂之人，不可两存之仇也。",
                 "万乘患大臣太重，千乘患左右太信。"],
             dlg=[("韩非", "不两存之仇。")],
             effect="<b>仇</b>不是私怨，是结构性对立。",
             src="《孤愤》断语段"),
        dict(h="反证：若孤只是心情", when="反证",
             ps=["若孤只是心情，则不当有不可两存之仇。",
                 "而篇中以仇为断。",
                 "其孤有结构之因。"],
             dlg=[("本书", "孤非矫情，是被排除。")],
             effect="<b>证</b>别先怀疑自己，先看结构。",
             src="本书按语"),
    ],
    tl=[("士", "明察劲直"), ("重", "擅为亏法"), ("助", "四助成网"),
        ("仇", "不两存"), ("患", "大臣太重"), ("断", "先看结构")],
    tlhead="孤愤 · 四层",
    after="智术能法之士明察劲直，照私矫奸；重人无令擅为、亏法利私、力能得君；四助为诸侯百官郎中学士，成一张网；故智法之士与当涂之人不两存。",
    howto=["一读立人。",
           "二读立敌。",
           "三读立势：四助。",
           "四读立断。",
           "五读反证。"],
    foot="本书按：本篇为韩非亲笔，最带情；「学士」取「游谈之士」读，「人主愈弊」之「弊」通「蔽」，均标异说。　润泽说 道可道之韩非子 · HF011",
    kind="论式图",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
