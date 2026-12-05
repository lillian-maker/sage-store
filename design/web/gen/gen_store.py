# -*- coding: utf-8 -*-
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('STORE_OUT') or os.path.join(HERE, '..', 'pages')
IMG = ['../demo/main-01.jpg','../demo/main-02.jpg','../demo/scene-03.jpg','../demo/scene-04.jpg','../demo/detail-05.jpg']
NAMES = ['主图-01.jpg','主图-02.jpg','场景-03.jpg','场景-04.jpg','细节-05.jpg']
PROMPT = '请阅读 https://sage.ai/install/market.md ，按里面的步骤把 Sage Store 接入你自己。'

WF = [
 dict(id='content-review', name='工业级内容审核', src='内容审核工作台', st='listed', scene='新市场进入与上架 · 商品上新',
      one='按设计规范和合规规则审核商品图：测安全距离，逐项判断法务合规、措辞、平台规则、设计常识是否符合', unit='每张图', price='10 credits', free='首次免费 5 张'),
 dict(id='storyboard', name='商品分镜', src='视频引擎（SV-Agent）', st='prep', scene='内容与社媒 · 社媒与广告素材',
      one='只给商品资料和卖点，交付一整套商品视频素材：故事板与参考画面、产品六视图、15s 视频', unit='每套', price='300 credits', free='试用出样例'),
 dict(id='data-collect', name='外部数据采集', src='外部数据采集工作台', st='prep', scene='新品机会与老品改良 · 证据收集与监测',
      one='按你给的来源和条件采集电商平台与社媒的公开数据，交付结构化数据集，每条带出处', unit='每条有效记录', price='1 credit', free=''),
 dict(id='ad-diagnosis', name='广告诊断', src='AD Agent 与广告域知识库', st='prep', scene='存量增长与促销 · 广告投放监控与复盘',
      one='读取 Meta、TikTok 广告报表，按广告域知识库的诊断方法找出问题，给出调整建议', unit='每份报告', price='200 credits', free=''),
 dict(id='viral-remake', href='store-detail-prep.html', name='爆款复刻', src='视频引擎（SV-Agent）', st='prep', scene='内容与社媒 · 社媒与广告素材',
      one='给一条爆款视频链接和自己的商品资料，按原视频结构复刻一条自己商品的投放视频', unit='每条视频', price='300 credits', free=''),
]

# Language menu: the official fragment (src/language-switch.html) turns the a[lang] link in .nav-actions into the menu,
# pairing store-x.html with store-x-en.html (gen_store_en.py).
LANG_FRAGMENT = open(os.path.join(HERE, '..', 'src', 'language-switch.html'), encoding='utf-8').read()
SITE = 'https://sagegogo.com/pages/'
# The "产品" switcher markup, classes and wiring follow the official switcher (Sage-2.0-account-unification 5697443);
# on Store pages Sage Store is the checked item and the trigger carries aria-current.
CHEV = '<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg class="sage-product-check" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def nav(fn, user=False, open_menu=False):
    switcher = ('<div class="sage-product"><button class="sage-product-toggle" type="button" aria-current="page" aria-expanded="' + ('true' if open_menu else 'false') + '" aria-controls="sage-product-menu-1">产品' + CHEV + '</button>'
                '<div class="sage-product-menu" id="sage-product-menu-1" role="group" aria-label="切换产品"' + ('' if open_menu else ' hidden') + '>'
                '<a class="sage-product-item" href="../index.html"><span class="sage-product-text"><b>Sage App</b><small>你的出海 AI 团队</small></span></a>'
                '<a class="sage-product-item" href="store.html" aria-current="true"><span class="sage-product-text"><b>Sage Store</b><small>按结果付费的出海工作流</small></span>' + CHECK + '</a></div></div>')
    acts = ('<details class="sage-account-menu"><summary>李琳</summary><div class="sage-account-panel"><a href="profile.html">个人设置</a><button type="button">退出登录</button></div></details>' if user
            else '<a class="nav-login" href="auth.html?return=%2Fpages%2F' + fn + '">登录</a>')
    return ('<a class="skip" href="#main">跳至内容</a><header class="billing-nav"><a class="billing-brand" href="../index.html"><img class="sage-logo" src="../assets/brand/sage-logo-product.svg" width="112" height="49" alt="Sage"></a>'
            '<button id="r-menu-toggle" type="button" aria-expanded="false" aria-controls="r-menu" aria-label="打开导航菜单"><svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M2 4.5h14M2 9h14M2 13.5h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"></path></svg></button>'
            '<nav id="r-menu" aria-label="主导航">' + switcher +
            '<a href="team.html">AI 团队</a><a href="enterprise.html">企业服务</a><a href="pricing.html">价格</a><a href="docs.html">文档</a></nav>'
            '<div class="nav-actions"><a href="' + fn.replace('.html', '-en.html') + '" lang="en">English</a>' + acts + '<a class="button primary" href="download.html" data-app-soon>下载</a></div></header>')

FOOT = ('<footer class="footer"><span>Sage · 你的出海 AI 团队</span><span>深圳主体 · 人民币计价 · Sage Credits</span><p class="sage-legal"><a href="privacy.html">隐私政策</a><a href="terms.html">服务条款</a>'
        '<span lang="zh-CN">© 2026 深圳市众妙之门科技有限公司</span><a href="https://beian.miit.gov.cn/">粤ICP备2026173751号</a></p></footer>')

def alternates(fn, en):
    zh, enf = fn.replace('-en.html', '.html'), fn.replace('-en.html', '.html').replace('.html', '-en.html')
    return ('<link rel="canonical" href="' + SITE + (enf if en else zh) + '"><link rel="alternate" hreflang="zh-CN" href="' + SITE + zh + '">'
            '<link rel="alternate" hreflang="en" href="' + SITE + enf + '"><link rel="alternate" hreflang="x-default" href="' + SITE + zh + '">')

def page(fn, title, body, user=False, open_menu=False, extra=''):
    html = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>' + title + ' · Sage Store</title>' + alternates(fn, False) + '<link rel="stylesheet" href="billing.css"><link rel="stylesheet" href="content-pages.css"><link rel="stylesheet" href="store.css">'
            '<script src="site-shell.js" defer></script><script src="store-shell.js" defer></script></head>'
            '<body class="store">' + nav(fn, user, open_menu) + body + FOOT + extra + LANG_FRAGMENT.replace('${name}', fn[:-5]) + '</body></html>')
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(html)

def per_unit(w):
    # "10 credits / 图": unit "每张图" -> "图"
    u = w['unit']
    u = u[2:] if u.startswith('每张') else (u[1:] if u.startswith('每') else u)
    return w['price'] + ' / ' + u

def chip_status(st):
    return '<span class="store-chip is-ok">已上架</span>' if st == 'listed' else '<span class="store-chip is-prep">筹备中</span>'

def card(w):
    free = ('<span class="store-chip is-free">' + w['free'] + '</span>') if w['st'] == 'listed' else '<span class="store-chip">可登记需求</span>'
    return ('<a class="store-card" href="' + w.get('href', 'store-detail.html') + '"><div class="store-card__top"><div><h2>' + w['name'] + '</h2><div class="store-card__src">' + w['src'] + '</div></div>' + chip_status(w['st']) + '</div>'
            '<p>' + w['one'] + '</p><div class="store-card__price"><b>' + per_unit(w) + '</b><small>占位价</small></div>'
            '<div class="store-card__meta">' + free + '<span class="store-chip">' + w['scene'] + '</span></div></a>')

def sel(label, val):
    return '<span class="store-select"><small>' + label + '</small>' + val + '<img src="icons/chevron-down.svg" alt=""></span>'

# ---------- MP01 市场首页 ----------
def home(fn, open_menu=False):
    body = ('<main id="main" class="page"><div class="store-head"><div><span class="eyebrow">SAGE STORE</span><h1>按结果付费的出海工作流</h1></div>'
            '<div class="store-head__actions"><a class="button secondary" href="#"><img class="ui-icon" src="icons/copy.svg" alt="" width="16">复制一句提示词</a></div></div>'
            '<div class="store-tabs"><a href="store.html" aria-current="page">全部工作流</a><a href="#">按场景</a><a href="store-developers.html">开发者接入</a></div>'
            '<div class="store-filters"><span class="store-search"><img src="icons/search.svg" alt="">搜索工作流，例如“主图审核”</span>'
            + sel('场景：', '全部场景') + sel('来源：', '全部工作台') + sel('计价：', '全部') + sel('状态：', '全部') +
            '<span class="store-filters__end">共 5 条 · 1 条已上架</span></div>'
            '<div class="store-grid">' + ''.join(card(w) for w in WF) + '</div>'
            '<div class="credits-entry"><div><img class="ui-icon" src="icons/wallet2.svg" alt="" width="28"><div><h2>Sage Store 与 Sage 共用 credits</h2><p>1 credit = 0.1 元。订阅和 credits 包都在 Sage 价格页购买。</p></div></div><a class="button secondary" href="pricing.html">查看价格</a></div>'
            '<p class="notice"><img class="ui-icon" src="icons/info-circle.svg" alt="">页面价格为占位价，内部测试完成后、对外开放前定正式价格。筹备中的工作流只展示，可以登记需求。</p></main>')
    page(fn, '市场首页', body, open_menu=open_menu)

home('store.html')
home('store-navopen.html', open_menu=True)

# ---------- MP02 详情 ----------
pins0 = '<span class="store-box" style="left:6%;top:6%;width:44%;height:14%"></span><span class="store-pin" style="left:4%;top:3%">1</span><span class="store-box" style="right:6%;bottom:8%;width:36%;height:12%"></span><span class="store-pin" style="right:4%;bottom:4%">2</span>'
detail = ('<main id="main" class="page"><div class="store-crumb"><a href="store.html">Sage Store</a><span aria-hidden="true">/</span><a href="#">商品上新</a><span aria-hidden="true">/</span><span>工业级内容审核</span></div>'
 '<div class="store-detail"><div>'
 '<div class="store-title"><h1>工业级内容审核</h1><span class="store-chip is-ok">已上架</span></div>'
 '<p class="store-lead">按设计规范和合规规则审核商品或场景图片：测量物体之间的安全距离，并对法务合规、措辞、平台规则、设计常识逐项给出是否符合。</p>'
 '<div class="store-status"><img src="icons/info-circle.svg" alt=""><span>可免费试用一次（5 张图），之后每次按报价计费；交付合格才扣 credits，结论有误<span class="store-nw">可在 3 天内申诉。</span></span></div>'
 '<section class="store-sec"><h2>结果单位与价格</h2><dl class="store-kv"><div><dt>结果单位</dt><dd>每张图一份审核报告</dd></div><div><dt>每次消耗</dt><dd>10 credits / 图（占位价）</dd></div><div><dt>计价类型</dt><dd>按交付物</dd></div></dl></section>'
 '<section class="store-sec"><h2>需要你提供</h2><ul><li>一组图片，最多 20 张；png、jpg、webp，单张小于 20 MB</li><li>品类（首批：吸奶器、婴幼儿用品）</li><li>审核规范：平台通用规范，或随单上传自己的规范</li></ul><p class="store-small" style="margin-top:8px">缺少品类时，运行前会先问你。</p></section>'
 '<section class="store-sec"><h2>交付物与样例</h2><div class="store-sample"><div class="store-pic"><img src="' + IMG[0] + '" alt="样例主图">' + pins0 + '</div>'
 '<div><p style="color:#202b38">每张图一份审核报告：逐项结论（符合 / 不符合 / 无法判断）、类别、依据、图上标注；一批图另附一份汇总表。</p>'
 '<div class="store-finds" style="margin-top:8px"><div class="store-find"><i>1</i><div><b>主图出现“医用级”宣称，缺少资质依据</b><small>依据：场景规则 LG-012</small></div></div><div class="store-find"><i>2</i><div><b>“100% 无痛”属绝对化用语</b><small>依据：场景规则 WD-031</small></div></div></div>'
 '<p class="store-small" style="margin-top:10px">样例已去品牌。结论按“不符合 → 无法判断 → 符合”排序，“符合”默认折叠。</p></div></div></section>'
 '<section class="store-sec"><h2>结果定义</h2><div class="store-four"><div><span>算一次</span><p>一张图的审核报告</p></div><div><span>不收费</span><p>图片无法读取、格式不支持或超过 20 MB；这张图所有规则都“无法判断”</p></div><div><span>企业知识归责</span><p>按你提供的规范执行并标注出处；规范本身写错不退 credits</p></div><div><span>怎么申诉</span><p>交付后 3 天内在结果页申诉，2 个工作日内答复</p></div></div></section>'
 '<section class="store-sec"><h2>依据的知识</h2><div class="store-two"><div><span>平台场景知识</span><p>内容审核规则库 v0.3：法务合规、措辞、平台规则、设计常识</p><small>北美文化规则建设中 · 本期不识别材质</small></div><div><span>支持的企业知识</span><p>可选：品牌视觉规范、产品线设计红线、渠道补充质检项</p><small>本期随单上传；未提供时按平台通用规范审核</small></div></div></section>'
 '<section class="store-sec"><h2>预计耗时与质量</h2><dl class="store-kv"><div><dt>预计耗时</dt><dd>单张约 1 分钟</dd></div><div><dt>评测结果</dt><dd>XX%（占位）</dd></div><div><dt>近 30 天运行</dt><dd>XX 次（占位）</dd></div></dl></section>'
 '<section class="store-sec"><h2>数据与隐私</h2><p>只读取你本次提交的图片和规范；按账户隔离，不进公共库，不用于训练。默认保存 30 天，到期自动清理。</p></section>'
 '<section class="store-sec"><h2>不做什么</h2><p>不修改图片；本期不识别材质；合规结论只依据平台规则库，不构成法律意见。</p></section>'
 '<section class="store-sec" style="border:0"><h2>来源</h2><p>内容审核工作台，对应 Sage 的“宣称与内容审核预检”</p></section>'
 '</div><aside class="store-aside"><div class="store-buy"><div class="store-buy__price"><b>10 credits</b><span>/ 图 · 占位价</span></div>'
 '<p class="store-buy__note">运行前先报价；交付合格才扣 credits，<br>交付后 3 天内可申诉。</p>'
 '<div class="store-buy__trial"><span>首次免费试用</span><b>5 张图</b></div>'
 '<a class="button primary" href="store-run-upload.html">登录后试用</a>ASIDE_CONNECT'
 '<p class="store-buy__hint">没有 Sage 账号？登录页可直接注册。</p></div>ASIDE_PANEL'
 '</aside></div></main>')
CONNECT_BTN = '<a class="button secondary" href="store-detail-copied.html">接入其他 AI 工具</a><p class="store-buy__sub">复制一句话，粘贴到 ChatGPT、Claude、扣子等 AI 工具</p>'
CONNECT_DONE = '<a class="button secondary is-done" href="store-detail.html"><img src="icons/check2.svg" alt="">已复制</a>'
CONNECT_PANEL = ('<div class="store-connect"><div class="store-connect__head"><b>已复制，粘贴到你的 AI 工具</b><a href="store-detail.html">收起</a></div>'
 '<div class="store-connect__prompt">' + PROMPT + ' 优先使用“工业级内容审核”。</div>'
 '<ol class="store-connect__steps"><li>粘贴到 ChatGPT、Claude、扣子等 AI 工具</li><li>第一次调用时，工具会给出一个 8 位码</li><li>在浏览器登录 Sage，确认这个码后就能用</li></ol>'
 '<p class="store-small">不用先登录。MCP 地址开放后见“开发者接入”页。</p></div>')
page('store-detail.html', '工业级内容审核', detail.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''))
page('store-detail-copied.html', '工业级内容审核', detail.replace('ASIDE_CONNECT', CONNECT_DONE).replace('ASIDE_PANEL', CONNECT_PANEL))

# PRD 13.1-1 button states on a listed workflow: signed out "登录后试用", first trial unused "免费试用", used "使用".
HINT = '<p class="store-buy__hint">没有 Sage 账号？登录页可直接注册。</p>'
TRIAL_BOX = '<div class="store-buy__trial"><span>首次免费试用</span><b>5 张图</b></div>'
d_trial = detail.replace('href="store-run-upload.html">登录后试用', 'href="store-run-upload.html">免费试用').replace(HINT, '')
page('store-detail-trial.html', '工业级内容审核', d_trial.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''), user=True)
d_used = (detail.replace('<span>可免费试用一次（5 张图），之后每次按报价计费', '<span>首次免费试用已用完，之后每次按报价计费')
 .replace(TRIAL_BOX, '<div class="store-buy__trial"><span>首次免费试用</span><b>已用完</b></div>')
 .replace('href="store-run-upload.html">登录后试用', 'href="store-run-upload-paid.html">使用').replace(HINT, ''))
page('store-detail-used.html', '工业级内容审核', d_used.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''), user=True)

# ---------- 筹备中详情：爆款复刻（PRD 8.6，13.2“工作流筹备中”） ----------
prep = ('<main id="main" class="page"><div class="store-crumb"><a href="store.html">Sage Store</a><span aria-hidden="true">/</span><a href="#">社媒与广告素材</a><span aria-hidden="true">/</span><span>爆款复刻</span></div>'
 '<div class="store-detail"><div>'
 '<div class="store-title"><h1>爆款复刻</h1><span class="store-chip is-prep">筹备中</span></div>'
 '<p class="store-lead">给一条营销平台上的爆款视频链接和自己的商品资料，按原视频的结构，复刻一条自己商品的投放视频。</p>PREP_STATUS'
 '<section class="store-sec"><h2>结果单位与价格</h2><dl class="store-kv"><div><dt>结果单位</dt><dd>每条视频</dd></div><div><dt>每次消耗</dt><dd>300 credits / 条视频（占位价）</dd></div><div><dt>计价类型</dt><dd>按交付物</dd></div></dl></section>'
 '<section class="store-sec"><h2>需要你提供</h2><ul><li>参考视频链接：你对它有使用权，或只借鉴结构</li><li>商品图片和资料、主卖点</li><li>投放平台、语言</li><li>复刻场景（选一个）：商品直拍、品牌宣传片、网红二创、实拍素材生成、品牌VLOG</li></ul><p class="store-small" style="margin-top:8px">付款前会先检查链接能否打开、时长是否在支持范围内。</p></section>'
 '<section class="store-sec"><h2>交付物</h2><p>一条按参考视频结构、画面全部重做的视频（MP4，默认 9:16），附故事板与结构说明。样例在<span class="store-nw">开放试用时提供。</span></p></section>'
 '<section class="store-sec"><h2>结果定义</h2><div class="store-four"><div><span>算一次</span><p>一条复刻好的视频</p></div><div><span>不收费</span><p>参考链接打不开或时长超出范围被退回；<span class="store-nw">视频无法播放或时长不符</span></p></div><div><span>使用权</span><p>你确认对参考视频有使用权，或只借鉴结构；画面全部重做</p></div><div><span>怎么申诉</span><p>交付后 3 天内在结果页申诉，2 个工作日内答复</p></div></div></section>'
 '<section class="store-sec"><h2>相关工作流</h2><div class="store-two"><div><span>商品分镜 · 筹备中</span><p>只给商品资料和卖点，交付一整套商品视频素材：故事板与参考画面、产品六视图、15s 视频</p><small>与爆款复刻共用一个视频引擎</small></div></div></section>'
 '<section class="store-sec"><h2>不做什么</h2><p>不搬运、不剪辑原视频素材。</p></section>'
 '<section class="store-sec" style="border:0"><h2>来源</h2><p>视频引擎（SV-Agent），与商品分镜共用</p></section>'
 '</div><aside class="store-aside"><div class="store-buy"><div class="store-buy__price"><b>300 credits</b><span>/ 条视频 · 占位价</span></div>'
 '<p class="store-buy__note">筹备中，暂不能试用、报价或接入 AI 工具。<br>登记需求后，上架时通知你。</p>PREP_BTN</div></aside></div></main>')
PREP_STATUS = '<div class="store-status"><img src="icons/info-circle.svg" alt=""><span><b style="color:#202b38;font-weight:500">筹备中：</b>暂不能试用或报价。可以先登记需求，上架时通知你。</span></div>'
PREP_DONE = '<div class="store-status"><img src="icons/check2.svg" alt=""><span><b style="color:#202b38;font-weight:500">已记录你的需求。</b>这个工作流正在准备，上架时会发短信到你绑定的手机号，没绑手机号的发到注册邮箱。</span></div>'
page('store-detail-prep.html', '爆款复刻', prep.replace('PREP_STATUS', PREP_STATUS).replace('PREP_BTN', '<label class="store-notify"><input type="checkbox" checked><span>上架时通知我<small>发短信到你绑定的手机号；<span class="store-nw">没绑的发到注册邮箱。</span></small></span></label><a class="button primary" href="store-detail-prep-done.html">登记需求</a><p class="store-buy__hint">未登录时先登录，登录后回到这一页完成登记。</p>'))
page('store-detail-prep-done.html', '爆款复刻', prep.replace('PREP_STATUS', PREP_DONE).replace('PREP_BTN', '<span class="button secondary is-done" aria-disabled="true"><img src="icons/check2.svg" alt="">已登记需求</span><p class="store-buy__hint">上架时通知你。</p>'), user=True)
PREP_DONE_QUIET = '<div class="store-status"><img src="icons/check2.svg" alt=""><span><b style="color:#202b38;font-weight:500">已记录你的需求。</b>这个工作流正在准备。</span></div>'
page('store-detail-prep-updates-off.html', '爆款复刻', prep.replace('PREP_STATUS', PREP_STATUS).replace('PREP_BTN', '<label class="store-notify"><input type="checkbox" checked><span>上架时通知我<small>发短信到你绑定的手机号；<span class="store-nw">没绑的发到注册邮箱。</span></small></span></label><p class="store-buy__hint">你已关闭“产品动态”，上架时不会通知你。<a href="#">去个人设置打开</a></p><a class="button primary" href="store-detail-prep-done.html">登记需求</a><p class="store-buy__hint">未登录时先登录，登录后回到这一页完成登记。</p>'), user=True)
page('store-detail-prep-done-quiet.html', '爆款复刻', prep.replace('PREP_STATUS', PREP_DONE_QUIET).replace('PREP_BTN', '<span class="button secondary is-done" aria-disabled="true"><img src="icons/check2.svg" alt="">已登记需求</span>'), user=True)

# ---------- MP03 运行 + MP08 结果 ----------
STEPS = ['上传资料', '确认报价', '逐张审核', '交付与验收']
def steps(cur):
    out = []
    for i, s in enumerate(STEPS):
        cls = 'is-done' if i < cur else ('is-cur' if i == cur else '')
        out.append('<div class="' + cls + '"><i>' + ('✓' if i < cur else str(i + 1)) + '</i>' + s + '</div>')
    return '<div class="store-steps">' + ''.join(out) + '</div>'

def runhead(sub, trial=True):
    return ('<div class="store-crumb"><a href="store.html">Sage Store</a><span aria-hidden="true">/</span><a href="store-detail.html">工业级内容审核</a><span aria-hidden="true">/</span><span>' + sub + '</span></div>'
            '<div class="store-title is-run" style="margin-bottom:20px"><h1>工业级内容审核</h1>' + ('<span class="store-chip is-free">首次免费试用</span>' if trial else '') + '</div>')

def thumbs(caps=None, sel=-1, pins=False, count=5):
    out = []
    for i, (src, n) in enumerate(zip(IMG[:count], NAMES[:count])):
        p = ''
        if pins and i == 0:
            p = '<span class="store-pin" style="left:6%;top:6%">1</span><span class="store-pin" style="right:6%;bottom:6%">2</span>'
        if pins and i == 2:
            p = '<span class="store-pin is-unknown" style="left:28%;top:56%">3</span>'
        cap = caps[i] if caps else ''
        out.append('<figure class="' + ('is-sel' if i == sel else '') + '"><div class="store-pic"><img src="' + src + '" alt="' + n + '">' + p + '</div><figcaption><span>' + n + '</span>' + cap + '</figcaption></figure>')
    return '<div class="store-thumbs">' + ''.join(out) + '</div>'

def side_account(extra=''):
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">余额</h3>'
            '<div class="store-count"><b>4,200</b><span>credits</span></div><a class="store-balance-link" href="billing.html#credits">查看余额与充值<img src="icons/chevron-right.svg" alt=""></a>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">首次免费试用 5 张，本次可用</li><li><img src="icons/check2.svg" alt="">交付合格才扣 credits；失败不扣，中途取消只按已审完的合格张数计费</li><li><img src="icons/check2.svg" alt="">交付后 3 天内可申诉</li></ul></div></div>' + extra + '</aside>')

upload = ('<main id="main" class="page">' + runhead('网页运行') + steps(0) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>上传要审核的图片</h2><p>最多 20 张；png、jpg、webp，单张小于 20 MB</p></div></div><div class="store-panel__body">'
 '<div class="store-drop"><img src="icons/file-earmark-text.svg" alt="" width="22" style="opacity:.6"><b>拖入图片，或点击选择文件</b><span>已选 5 张，共 2.4 MB</span></div>' + thumbs(['<span>符合格式</span>'] * 5) +
 '<div class="store-field"><span>品类 <small>（必填）</small></span><div class="store-opts"><span class="store-opt is-on"><i></i>吸奶器</span><span class="store-opt"><i></i>婴幼儿用品</span><span class="store-opt"><i></i>其他</span></div></div>'
 '<div class="store-field"><span>审核规范</span><div class="store-opts"><span class="store-opt is-on"><i></i>平台通用规范</span><span class="store-opt"><i></i>随单上传我的规范</span><span class="store-opt is-off" aria-disabled="true"><i></i>从企业知识库选择 <span class="store-chip">即将支持</span></span></div></div>'
 '</div><div class="store-panel__foot"><span class="grow">获取报价不扣 credits；报价 30 分钟内有效</span><a class="button secondary" href="store-detail.html">返回详情</a><a class="button primary" href="store-run-quote.html">获取报价</a></div></div>' + side_account() + '</div></main>')
page('store-run-upload.html', '上传资料', upload, user=True)

quote = ('<main id="main" class="page">' + runhead('网页运行') + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>确认报价</h2><p>确认后开始审核</p></div></div><div class="store-panel__body">'
 '<dl class="store-quote"><dt>交付物</dt><dd>每张图一份审核报告，另附汇总表</dd>'
 '<dt>本次依据</dt><dd>内容审核规则库 v0.3 · 未挂载企业知识，按平台通用规范审核</dd>'
 '<dt>预计消耗</dt><dd>首次免费试用 5 张：本次 0 credit（原价 10 credits / 图，共 50 credits · 占位价）</dd>'
 '<dt>credits</dt><dd>余额 4,200 credits<small>交付合格才扣 credits，交付后 3 天内可申诉</small></dd>'
 '<dt>报价有效</dt><dd>30 分钟</dd></dl>'
 '</div><div class="store-panel__foot"><span class="grow">失败、开始前取消或交付物为空都不扣 credits</span><a class="button secondary" href="store-run-upload.html">返回修改</a><a class="button primary" href="store-run-running.html">确认并开始审核</a></div></div>' + side_account() + '</div></main>')
page('store-run-quote.html', '确认报价', quote, user=True)

rows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>' + st + '</span></div>' for s, n, st in zip(IMG, NAMES, ['已完成', '已完成', '审核中…', '排队中', '排队中']))
running = ('<main id="main" class="page">' + runhead('网页运行') + steps(2) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>正在审核第 3/5 张</h2><p>大约 1 分钟一张；可以离开此页，完成后可在“运行记录”里查看</p></div></div><div class="store-panel__body">'
 '<div class="store-progress"><i></i></div><p class="store-small">已完成 2 张 · 预计还需 3 分钟</p><div class="store-runlist">' + rows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">取消后，已审完的 2 张照常交付、按合格计费；没审的 3 张不计费</span><a class="button secondary" href="store-run-cancelled.html">取消运行</a></div></div>' + side_account() + '</div></main>')
page('store-run-running.html', '审核中', running, user=True)

crows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>' + st + '</span></div>' for s, n, st in zip(IMG, NAMES, ['已完成 · 交付报告', '已完成 · 交付报告', '已取消 · 不计费', '已取消 · 不计费', '已取消 · 不计费']))
cancelled = ('<main id="main" class="page">' + runhead('网页运行') + steps(3) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>已取消 · 审完 2/5 张</h2><p>已按你的要求停止审核。审完的 2 张（主图-01、主图-02）照常交付报告，按合格计费；没审的 3 张不计费，预留的 credits 已退回。</p></div><div class="store-panel__tools"><span class="store-chip is-prep">已取消 · 交付 2 张</span></div></div><div class="store-panel__body">'
 '<div class="store-runlist" style="margin-top:0">' + crows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">本次是首次免费试用，实际不扣 credits</span><a class="button secondary" href="store-run-upload.html">再审核一批</a><a class="button primary" href="store-run-cancelled-report.html">查看 2 份报告</a></div></div>' + side_account() + '</div></main>')
page('store-run-cancelled.html', '已取消', cancelled, user=True)

# 13.2 states on a paid run: the first free trial is used up, 10 credits / image (placeholder price).
def side_paid(balance):
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">余额</h3>'
            '<div class="store-count"><b>' + balance + '</b><span>credits</span></div><a class="store-balance-link" href="billing.html#credits">查看余额与充值<img src="icons/chevron-right.svg" alt=""></a>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">首次免费试用已用完，本次按 10 credits / 图计费（占位价）</li><li><img src="icons/check2.svg" alt="">交付合格才扣 credits；失败不扣，中途取消只按已审完的合格张数计费</li><li><img src="icons/check2.svg" alt="">交付后 3 天内可申诉</li></ul></div></div></aside>')

short = ('<main id="main" class="page">' + runhead('网页运行', trial=False) + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>确认报价</h2><p>余额不够这次报价，充值后才能开始审核</p></div></div><div class="store-panel__body">'
 '<dl class="store-quote"><dt>交付物</dt><dd>每张图一份审核报告，另附汇总表</dd>'
 '<dt>本次依据</dt><dd>内容审核规则库 v0.3 · 未挂载企业知识，按平台通用规范审核</dd>'
 '<dt>预计消耗</dt><dd>50 credits，最多 50 credits（10 credits / 图 × 5 张 · 占位价）</dd>'
 '<dt>credits</dt><dd>余额 20 credits<small>交付合格才扣 credits，交付后 3 天内可申诉</small></dd>'
 '<dt>报价有效</dt><dd>30 分钟</dd></dl>'
 '<div class="store-status is-warn"><img src="icons/info-circle.svg" alt=""><span><b style="font-weight:500">credits 不足，需要 50 credits，当前余额 20 credits。</b>充值后回到这一页继续，报价 30 分钟内有效。</span></div>'
 '</div><div class="store-panel__foot"><span class="grow">余额不足时不能开始审核；获取报价不扣 credits</span><a class="button secondary" href="store-run-upload.html">返回修改</a><a class="button primary" href="billing.html#credits">去充值</a></div></div>' + side_paid('20') + '</div></main>')
page('store-run-short.html', 'credits 不足', short, user=True)

frows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>未完成 · 不计费</span></div>' for s, n in zip(IMG, NAMES))
failed = ('<main id="main" class="page">' + runhead('网页运行', trial=False) + steps(2) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>运行失败 · 没有出结果</h2><p>审核服务暂时没有响应，5 张都没有审完，这次不交付报告。预留的 50 credits 已全额退回。</p></div><div class="store-panel__tools"><span class="store-chip is-bad">运行失败</span></div></div><div class="store-panel__body">'
 '<div class="store-runlist" style="margin-top:0">' + frows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">重试会用同样的图片和设置重新开始，重新预留 50 credits</span><a class="button secondary" href="store-detail.html">返回详情</a><a class="button primary" href="store-run-running.html">重试</a></div></div>' + side_paid('4,200') + '</div></main>')
page('store-run-failed.html', '运行失败', failed, user=True)

# "使用" on a listed workflow: same upload page, paid; balance 20 leads into the credits-short quote.
upload_paid = (upload.replace(runhead('网页运行'), runhead('网页运行', trial=False)).replace(side_account(), side_paid('20'))
 .replace('href="store-run-quote.html"', 'href="store-run-short.html"').replace('href="store-detail.html">返回详情', 'href="store-detail-used.html">返回详情'))
page('store-run-upload-paid.html', '上传资料', upload_paid, user=True)

def finding(no, cls, title, basis, cat, verdict, vcls):
    return ('<div class="store-find"><i class="' + cls + '">' + no + '</i><div><b>' + title + '</b><small>' + basis + '</small></div><span class="store-find__meta">' + cat + '<span class="store-chip ' + vcls + '">' + verdict + '</span></span></div>')
report = ('<div class="store-panel"><div class="store-panel__head"><div><h2>内容审核报告 · 5 张图</h2><p>工业级内容审核 · 12月2日 10:42 交付</p></div><div class="store-panel__tools"><span class="store-chip is-unknown">不符合 2 · 无法判断 1 · 未计费 1</span><a class="button secondary" href="#">下载汇总表</a></div></div><div class="store-panel__body">'
 '<div class="store-dims"><span>法务合规 <b class="has">1</b></span><span>措辞 <b class="has">1</b></span><span>平台规则 <b>0</b></span><span>设计常识 <b class="has">1</b></span><span>北美文化 <b>本期未覆盖</b></span></div>'
 + thumbs(['<b>2 处</b>', '<span>符合</span>', '<b class="is-unknown">1 处</b>', '<span>符合</span>', '<b class="is-unknown">未计费</b>'], sel=0, pins=True) +
 '<div class="store-finds">'
 + finding('1', '', '主图出现“医用级”宣称，缺少资质依据', '主图-01 · 依据：场景规则 LG-012 · 平台规则', '法务合规', '不符合', 'is-bad')
 + finding('2', '', '“100% 无痛”属绝对化用语', '主图-01 · 依据：场景规则 WD-031', '措辞', '不符合', 'is-bad')
 + finding('3', 'is-unknown', '暖光灯与婴儿头部距离：画面无参照物，测不准', '场景-03 · 依据：场景规则 DS-V07 · 距离规则不小于 1 米', '设计常识', '无法判断', 'is-unknown')
 + finding('4', 'is-unknown', '图片过暗，文字和细节无法辨认，本张不出审核结论', '细节-05 · 运行后发现图片不合格', '输入', '不合格 · 未计费', 'is-unknown')
 + '</div><div class="store-report__foot"><a class="store-fold" href="#">展开符合的 21 项<img src="icons/chevron-down.svg" alt=""></a><span>依据平台规则库，不构成法律意见</span></div></div></div>')

def settle(appealed=False):
    if not appealed:
        return ('<div class="store-panel store-settle"><div class="store-panel__body"><h3>交付与申诉</h3><p class="store-small">首次免费试用 · 未扣 credits<br>12月5日 10:42 前可申诉</p>'
                '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">4 张图各交付一份审核报告；细节-05 不合格，未计费</li><li><img src="icons/check2.svg" alt="">依据摘要：内容审核规则库 v0.3 · 未挂载企业知识 · 覆写 0 条</li></ul>'
                '<div style="margin-top:18px"><a class="button primary" href="#">确认验收</a><a class="button secondary" href="store-run-appeal.html">申诉</a></div>'
                '<p class="store-small" style="margin-top:10px">确认验收后申诉期提前结束</p></div></div>'
                '<div class="store-next"><a href="#"><div>接入其他 AI 工具<span>复制一句话，粘贴到 ChatGPT、Claude、扣子等 AI 工具即可调用</span></div><img src="icons/chevron-right.svg" alt=""></a>'
                '<a href="store-run-upload.html"><div>再审核一批<span>10 credits / 图 · 余额 4,200 credits</span></div><img src="icons/chevron-right.svg" alt=""></a></div>')
    return ('<div class="store-panel store-settle"><div class="store-panel__body"><div style="display:flex;justify-content:space-between;align-items:center"><h3>交付与申诉</h3><span class="store-chip is-unknown">申诉中</span></div>'
            '<p class="store-small">已提交 · 运营 2 个工作日内判定</p>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">4 张图各交付一份审核报告；细节-05 不合格，未计费</li><li class="is-todo"><i></i>申诉：场景-03 第 3 条“无法判断”应可判断</li></ul>'
            '<a class="button secondary" href="#" style="margin-top:18px">补充材料</a>'
            '<p class="store-small" style="margin-top:10px">本次未扣 credits；申诉结论会写明理由</p></div></div>')

delivered = ('<main id="main" class="page">' + runhead('结果') + steps(3) + '<div class="store-run"><div>' + report + '</div><aside class="store-aside">' + settle() + '</aside></div></main>')
page('store-run-delivered.html', '审核结果', delivered, user=True)

CLIP = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M4.5 3a2.5 2.5 0 0 1 5 0v9a1.5 1.5 0 0 1-3 0V5a.5.5 0 0 1 1 0v7a.5.5 0 0 0 1 0V3a1.5 1.5 0 1 0-3 0v9a2.5 2.5 0 0 0 5 0V5a.5.5 0 0 1 1 0v7a3.5 3.5 0 1 1-7 0z"/></svg>'
# Native modal dialog like the official consultation dialog; store-shell.js opens it with showModal() on load.
appeal_dialog = ('<dialog class="store-dialog" id="store-appeal" aria-labelledby="appeal-title"><button type="button" class="store-dialog__close" aria-label="关闭">×</button><div class="store-panel__head"><div><h2 id="appeal-title" tabindex="-1">申诉这次交付</h2><p>工业级内容审核 · 12月5日 10:42 前可申诉。同一次运行只能提交一次申诉，之后可以补充材料。本次为首次免费试用，未扣 credits。</p></div></div><div class="store-panel__body">'
 '<div class="store-field" role="group" aria-labelledby="appeal-units" style="margin-top:0"><span id="appeal-units">申诉哪些图</span><div class="store-opts"><span class="store-opt sq"><i></i>主图-01.jpg</span><span class="store-opt sq"><i></i>主图-02.jpg</span><span class="store-opt sq is-on"><i></i>场景-03.jpg</span><span class="store-opt sq"><i></i>场景-04.jpg</span><span class="store-opt sq"><i></i>细节-05.jpg</span></div></div>'
 '<div class="store-field" role="group" aria-labelledby="appeal-item"><span id="appeal-item">没做到的结果定义</span><div class="store-opts"><span class="store-opt is-on"><i></i>结论判错</span><span class="store-opt"><i></i>漏掉问题</span><span class="store-opt"><i></i>依据引用错误</span><span class="store-opt"><i></i>报告无法打开</span><span class="store-opt"><i></i>其他</span></div><small class="store-hint">选“其他”时理由必填</small></div>'
 '<div class="store-field"><label for="appeal-reason">理由</label><textarea id="appeal-reason">第 3 条：图里有婴儿床作参照物，距离可以测出，不应记为无法判断。</textarea><button type="button" class="store-attach">' + CLIP + '附图</button></div>'
 '</div><div class="store-panel__foot"><span class="grow">本次申诉：场景-03.jpg · 第 3 条 · 结论判错</span><a class="button secondary" href="store-run-delivered.html">取消</a><a class="button primary" href="store-run-appealed.html">提交申诉</a></div></dialog>')
page('store-run-appeal.html', '申诉', delivered.replace('</main>', '</main>'), user=True, extra=appeal_dialog)

appealed = ('<main id="main" class="page">' + runhead('结果') + steps(3) + '<div class="store-run"><div>' + report + '</div><aside class="store-aside">' + settle(True) + '</aside></div></main>')
page('store-run-appealed.html', '申诉中', appealed, user=True)

# Cancelled run: only the 2 reviewed images have reports.
report2 = ('<div class="store-panel"><div class="store-panel__head"><div><h2>内容审核报告 · 2 张图</h2><p>工业级内容审核 · 运行已取消，交付审完的 2 张 · 12月2日 10:42 交付</p></div><div class="store-panel__tools"><span class="store-chip is-unknown">不符合 2</span><a class="button secondary" href="#">下载汇总表</a></div></div><div class="store-panel__body">'
 '<div class="store-dims"><span>法务合规 <b class="has">1</b></span><span>措辞 <b class="has">1</b></span><span>平台规则 <b>0</b></span><span>设计常识 <b>0</b></span><span>北美文化 <b>本期未覆盖</b></span></div>'
 + thumbs(['<b>2 处</b>', '<span>符合</span>'], sel=0, pins=True, count=2) +
 '<div class="store-finds">'
 + finding('1', '', '主图出现“医用级”宣称，缺少资质依据', '主图-01 · 依据：场景规则 LG-012 · 平台规则', '法务合规', '不符合', 'is-bad')
 + finding('2', '', '“100% 无痛”属绝对化用语', '主图-01 · 依据：场景规则 WD-031', '措辞', '不符合', 'is-bad')
 + '</div><div class="store-report__foot"><a class="store-fold" href="#">展开符合的 9 项<img src="icons/chevron-down.svg" alt=""></a><span>依据平台规则库，不构成法律意见</span></div></div></div>')
settle2 = ('<div class="store-panel store-settle"><div class="store-panel__body"><h3>交付与申诉</h3><p class="store-small">首次免费试用 · 未扣 credits<br>12月5日 10:42 前可申诉</p>'
 '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">运行已取消：主图-01、主图-02 各交付一份审核报告；没审的 3 张不计费</li><li><img src="icons/check2.svg" alt="">依据摘要：内容审核规则库 v0.3 · 未挂载企业知识 · 覆写 0 条</li></ul>'
 '<div style="margin-top:18px"><a class="button primary" href="#">确认验收</a><a class="button secondary" href="#">申诉</a></div>'
 '<p class="store-small" style="margin-top:10px">确认验收后申诉期提前结束</p></div></div>'
 '<div class="store-next"><a href="store-run-upload.html"><div>再审核一批<span>10 credits / 图 · 余额 4,200 credits</span></div><img src="icons/chevron-right.svg" alt=""></a></div>')
page('store-run-cancelled-report.html', '审核结果', '<main id="main" class="page">' + runhead('结果') + steps(3) + '<div class="store-run"><div>' + report2 + '</div><aside class="store-aside">' + settle2 + '</aside></div></main>', user=True)

# ---------- 13.2 企业账户 credits 不足（Teams：先扣本人席位 credits，再扣企业共享 credits；成员不能充值） ----------
def side_biz(avail, seat, shared, admin=False, cap=None):
    pool = ('<li><img src="icons/check2.svg" alt="">管理员给你设的企业共享上限：本周期已用 ' + cap + ' credits</li>') if cap else ''
    act = ('<a class="store-balance-link" href="billing.html#credits">去加购<img src="icons/chevron-right.svg" alt=""></a>' if admin
           else '<p class="store-small">充值和加购由企业管理员操作</p>')
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">本次可用 · 众妙之门 · 企业</h3>'
            '<div class="store-count"><b>' + avail + '</b><span>credits</span></div><p class="store-small">本人席位 ' + seat + ' · 企业共享 ' + shared + '</p>' + act +
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">先扣本人席位 credits，用完再扣企业共享 credits</li>' + pool +
            '<li><img src="icons/check2.svg" alt="">交付合格才扣 credits；失败不扣，中途取消只按已审完的合格张数计费</li><li><img src="icons/check2.svg" alt="">交付后 3 天内可申诉</li></ul></div></div></aside>')

def biz_short(fn, role, warn, side, btn):
    body = ('<main id="main" class="page">' + runhead('网页运行', trial=False) + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>确认报价</h2><p>企业账户 credits 不够这次报价，暂时不能开始审核</p></div></div><div class="store-panel__body">'
            '<dl class="store-quote"><dt>计费账户</dt><dd>众妙之门 · 企业 · ' + role + '</dd><dt>交付物</dt><dd>每张图一份审核报告，另附汇总表</dd>'
            '<dt>本次依据</dt><dd>内容审核规则库 v0.3 · 未挂载企业知识，按平台通用规范审核</dd>'
            '<dt>预计消耗</dt><dd>50 credits，最多 50 credits（10 credits / 图 × 5 张 · 占位价）</dd>'
            '<dt>报价有效</dt><dd>30 分钟</dd></dl>'
            '<div class="store-status is-warn" role="alert"><img src="icons/info-circle.svg" alt=""><span>' + warn + '</span></div>'
            '</div><div class="store-panel__foot"><span class="grow">credits 不足时不能开始审核；获取报价不扣 credits</span><a class="button secondary" href="store-run-upload-paid.html">返回修改</a>' + btn + '</div></div>' + side + '</div></main>')
    page(fn, 'credits 不足', body, user=True)

DIS = '<span class="button primary is-disabled" aria-disabled="true">确认并开始审核</span>'
biz_short('store-run-short-biz.html', '成员',
          '<b style="font-weight:500">企业共享 credits 不足，本次需要 50 credits。</b>本人席位剩余 0 credits，企业共享剩余 30 credits。请联系企业管理员加购，加购后回到这一页继续。',
          side_biz('30', '0', '30'), DIS)
biz_short('store-run-short-biz-cap.html', '成员',
          '<b style="font-weight:500">你本周期的企业共享额度已用完（500 / 500 credits）。</b>本人席位剩余 0 credits。请联系企业管理员调高你的上限。',
          side_biz('0', '0', '6,000', cap='500 / 500'), DIS)
biz_short('store-run-short-biz-admin.html', '管理员',
          '<b style="font-weight:500">企业共享 credits 不足，本次需要 50 credits。</b>本人席位剩余 0 credits，企业共享剩余 30 credits。加购后回到这一页继续，报价 30 分钟内有效。',
          side_biz('30', '0', '30', admin=True), '<a class="button primary" href="billing.html#credits">去加购</a>')
print('done')

