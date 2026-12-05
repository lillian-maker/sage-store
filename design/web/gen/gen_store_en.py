# -*- coding: utf-8 -*-
# English Store pages: same markup and classes as gen_store.py, every page paired with its Chinese page (x.html <-> x-en.html).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('STORE_OUT') or os.path.join(HERE, '..', 'pages')
IMG = ['../demo/main-01.jpg','../demo/main-02.jpg','../demo/scene-03.jpg','../demo/scene-04.jpg','../demo/detail-05.jpg']
NAMES = ['main-01.jpg','main-02.jpg','scene-03.jpg','scene-04.jpg','detail-05.jpg']
PROMPT = 'Read https://sage.ai/install/market.md and follow its steps to connect Sage Store to yourself.'
WF_NAME = 'Industrial-grade content review'

WF = [
 dict(name=WF_NAME, src='Content review workbench', st='listed', scene='Market entry & listing · New launches',
      one='Review product images against design specs and compliance rules: measure safety distances and check legal, wording, platform and design rules item by item', unit='image', price='10 credits', free='First 5 images free'),
 dict(name='Product storyboard', src='Video engine (SV-Agent)', st='prep', scene='Content & social · Social and ad creatives',
      one='From product details and selling points only, deliver a full video kit: storyboard with reference frames, six product views and a 15s video', unit='set', price='300 credits', free=''),
 dict(name='External data collection', src='External data collection workbench', st='prep', scene='Product opportunities · Evidence and monitoring',
      one='Collect public e-commerce and social data from the sources and filters you set, delivered as a structured dataset with a source for every row', unit='valid record', price='1 credit', free=''),
 dict(name='Ad diagnosis', src='AD Agent and ad knowledge base', st='prep', scene='Growth & promotions · Ad monitoring and review',
      one='Read Meta and TikTok ad reports, find issues with the diagnosis methods in the ad knowledge base and suggest adjustments', unit='report', price='200 credits', free=''),
 dict(name='Viral video remake', href='store-detail-prep-en.html', src='Video engine (SV-Agent)', st='prep', scene='Content & social · Social and ad creatives',
      one='Give a viral video link and your product details; get an ad video for your product that follows the original structure', unit='video', price='300 credits', free=''),
]

LANG_FRAGMENT = open(os.path.join(HERE, '..', 'src', 'language-switch.html'), encoding='utf-8').read()
SITE = 'https://sagegogo.com/pages/'
CHEV = '<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg class="sage-product-check" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def zh(fn):
    return fn.replace('-en.html', '.html')

def nav(fn, user=False, open_menu=False):
    # Switcher labels are the official English ones (Sage-2.0-account-unification 5697443, site-shell.js:185).
    switcher = ('<div class="sage-product"><button class="sage-product-toggle" type="button" aria-current="page" aria-expanded="' + ('true' if open_menu else 'false') + '" aria-controls="sage-product-menu-1">Product' + CHEV + '</button>'
                '<div class="sage-product-menu" id="sage-product-menu-1" role="group" aria-label="Switch product"' + ('' if open_menu else ' hidden') + '>'
                '<a class="sage-product-item" href="../index-en.html"><span class="sage-product-text"><b>Sage App</b><small>Your AI team for global commerce</small></span></a>'
                '<a class="sage-product-item" href="store-en.html" aria-current="true"><span class="sage-product-text"><b>Sage Store</b><small>Pay-per-outcome commerce workflows</small></span>' + CHECK + '</a></div></div>')
    acts = ('<details class="sage-account-menu"><summary>李琳</summary><div class="sage-account-panel"><a href="profile-en.html">Personal settings</a><button type="button">Sign out</button></div></details>' if user
            else '<a class="nav-login" href="auth-en.html?return=%2Fpages%2F' + fn + '">Sign in</a>')
    return ('<a class="skip" href="#main">Skip to content</a><header class="billing-nav"><a class="billing-brand" href="../index-en.html"><img class="sage-logo" src="../assets/brand/sage-logo-product.svg" width="112" height="49" alt="Sage"></a>'
            '<button id="r-menu-toggle" type="button" aria-expanded="false" aria-controls="r-menu" aria-label="Open navigation menu"><svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M2 4.5h14M2 9h14M2 13.5h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"></path></svg></button>'
            '<nav id="r-menu" aria-label="Main navigation">' + switcher +
            '<a href="team-en.html">AI team</a><a href="enterprise-en.html">Enterprise</a><a href="pricing-en.html">Pricing</a><a href="docs-en.html">Docs</a></nav>'
            '<div class="nav-actions"><a href="' + zh(fn) + '" lang="zh-CN">中文</a>' + acts + '<a class="button primary" href="download-en.html" data-app-soon>Download</a></div></header>')

FOOT = ('<footer class="footer"><span>Sage · Your AI team for global commerce</span><span>Shenzhen company · CNY pricing · Sage Credits</span><p class="sage-legal"><a href="privacy-en.html">Privacy Policy</a><a href="terms-en.html">Terms of Service</a>'
        '<span lang="zh-CN">© 2026 深圳市众妙之门科技有限公司</span><a href="https://beian.miit.gov.cn/" lang="zh-CN">粤ICP备2026173751号</a></p></footer>')

def alternates(fn):
    return ('<link rel="canonical" href="' + SITE + fn + '"><link rel="alternate" hreflang="zh-CN" href="' + SITE + zh(fn) + '">'
            '<link rel="alternate" hreflang="en" href="' + SITE + fn + '"><link rel="alternate" hreflang="x-default" href="' + SITE + zh(fn) + '">')

def page(fn, title, body, user=False, open_menu=False, extra=''):
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>' + title + ' · Sage Store</title>' + alternates(fn) + '<link rel="stylesheet" href="billing.css"><link rel="stylesheet" href="content-pages.css"><link rel="stylesheet" href="store.css">'
            '<script src="site-shell.js" defer></script><script src="store-shell.js" defer></script></head>'
            '<body class="store">' + nav(fn, user, open_menu) + body + FOOT + extra + LANG_FRAGMENT.replace('${name}', zh(fn)[:-5]) + '</body></html>')
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(html)

def per_unit(w):
    return w['price'] + ' / ' + w['unit']

def chip_status(st):
    return '<span class="store-chip is-ok">Listed</span>' if st == 'listed' else '<span class="store-chip is-prep">In preparation</span>'

def card(w):
    free = ('<span class="store-chip is-free">' + w['free'] + '</span>') if w['st'] == 'listed' else '<span class="store-chip">Register interest</span>'
    return ('<a class="store-card" href="' + w.get('href', 'store-detail-en.html') + '"><div class="store-card__top"><div><h2>' + w['name'] + '</h2><div class="store-card__src">' + w['src'] + '</div></div>' + chip_status(w['st']) + '</div>'
            '<p>' + w['one'] + '</p><div class="store-card__price"><b>' + per_unit(w) + '</b><small>Placeholder price</small></div>'
            '<div class="store-card__meta">' + free + '<span class="store-chip">' + w['scene'] + '</span></div></a>')

def sel(label, val):
    return '<span class="store-select"><small>' + label + '</small>' + val + '<img src="icons/chevron-down.svg" alt=""></span>'

# ---------- MP01 Store home ----------
def home(fn, open_menu=False):
    body = ('<main id="main" class="page"><div class="store-head"><div><span class="eyebrow">SAGE STORE</span><h1>Pay-per-outcome commerce workflows</h1></div>'
            '<div class="store-head__actions"><a class="button secondary" href="#"><img class="ui-icon" src="icons/copy.svg" alt="" width="16">Copy a one-line prompt</a></div></div>'
            '<div class="store-tabs"><a href="store-en.html" aria-current="page">All workflows</a><a href="#">By scenario</a><a href="store-developers-en.html">For developers</a></div>'
            '<div class="store-filters"><span class="store-search"><img src="icons/search.svg" alt="">Search workflows, e.g. “main image review”</span>'
            + sel('Scenario: ', 'All') + sel('Source: ', 'All workbenches') + sel('Pricing: ', 'All') + sel('Status: ', 'All') +
            '<span class="store-filters__end">5 workflows · 1 listed</span></div>'
            '<div class="store-grid">' + ''.join(card(w) for w in WF) + '</div>'
            '<div class="credits-entry"><div><img class="ui-icon" src="icons/wallet2.svg" alt="" width="28"><div><h2>Sage Store and Sage share credits</h2><p>1 credit = CNY 0.1. Subscriptions and credit packs are sold on the Sage pricing page.</p></div></div><a class="button secondary" href="pricing-en.html">View pricing</a></div>'
            '<p class="notice"><img class="ui-icon" src="icons/info-circle.svg" alt="">Prices on this page are placeholders. Final prices are set after internal testing and before public launch. Workflows in preparation are shown only; you can register interest.</p></main>')
    page(fn, 'Store home', body, open_menu=open_menu)

home('store-en.html')
home('store-navopen-en.html', open_menu=True)

# ---------- MP02 Detail ----------
pins0 = '<span class="store-box" style="left:6%;top:6%;width:44%;height:14%"></span><span class="store-pin" style="left:4%;top:3%">1</span><span class="store-box" style="right:6%;bottom:8%;width:36%;height:12%"></span><span class="store-pin" style="right:4%;bottom:4%">2</span>'
detail = ('<main id="main" class="page"><div class="store-crumb"><a href="store-en.html">Sage Store</a><span aria-hidden="true">/</span><a href="#">New launches</a><span aria-hidden="true">/</span><span>' + WF_NAME + '</span></div>'
 '<div class="store-detail"><div>'
 '<div class="store-title"><h1>' + WF_NAME + '</h1><span class="store-chip is-ok">Listed</span></div>'
 '<p class="store-lead">Reviews product and scene images against design specs and compliance rules: measures safety distances between objects and gives a pass or fail for each legal, wording, platform and design rule.</p>'
 '<div class="store-status"><img src="icons/info-circle.svg" alt=""><span>Try it free once (5 images); after that each run is charged by its quote. Credits are charged only for accepted deliverables; if a result is wrong, you can appeal within 3 days.</span></div>'
 '<section class="store-sec"><h2>Outcome unit and price</h2><dl class="store-kv"><div><dt>Outcome unit</dt><dd>One review report per image</dd></div><div><dt>Cost per run</dt><dd>10 credits / image (placeholder price)</dd></div><div><dt>Pricing type</dt><dd>Per deliverable</dd></div></dl></section>'
 '<section class="store-sec"><h2>What you provide</h2><ul><li>A set of images, up to 20; png, jpg or webp, each under 20 MB</li><li>Category (first release: breast pumps, baby products)</li><li>Review standard: the platform’s general standard, or your own uploaded with the order</li></ul><p class="store-small" style="margin-top:8px">If the category is missing, you’ll be asked before the run starts.</p></section>'
 '<section class="store-sec"><h2>Deliverables and sample</h2><div class="store-sample"><div class="store-pic"><img src="' + IMG[0] + '" alt="Sample main image">' + pins0 + '</div>'
 '<div><p style="color:#202b38">One review report per image: a result for each rule (Pass / Fail / Undetermined), category, basis and on-image marks; each batch also gets a summary sheet.</p>'
 '<div class="store-finds" style="margin-top:8px"><div class="store-find"><i>1</i><div><b>Main image claims “medical grade” without proof of certification</b><small>Basis: scenario rule LG-012</small></div></div><div class="store-find"><i>2</i><div><b>“100% painless” is an absolute claim</b><small>Basis: scenario rule WD-031</small></div></div></div>'
 '<p class="store-small" style="margin-top:10px">Brands are removed from the sample. Results are sorted Fail → Undetermined → Pass; passes are collapsed by default.</p></div></div></section>'
 '<section class="store-sec"><h2>Outcome definition</h2><div class="store-four"><div><span>One run</span><p>The review report for one image</p></div><div><span>Not charged</span><p>The image can’t be read, its format isn’t supported or it’s over 20 MB; or every rule on it is “Undetermined”</p></div><div><span>Your standard</span><p>We follow the standard you provide and cite it; errors in the standard itself are not refunded</p></div><div><span>How to appeal</span><p>Appeal on the result page within 3 days of delivery; we reply within 2 business days</p></div></div></section>'
 '<section class="store-sec"><h2>Knowledge it uses</h2><div class="store-two"><div><span>Platform scenario knowledge</span><p>Content review rule base v0.3: legal, wording, platform rules, design basics</p><small>North American cultural rules in progress · not yet applied in reviews</small></div><div><span>Your company knowledge</span><p>Optional: brand visual guidelines, product-line design red lines, channel QC items</p><small>Upload with the order for now; without it, the platform’s general standard is used</small></div></div></section>'
 '<section class="store-sec"><h2>Time and quality</h2><dl class="store-kv"><div><dt>Estimated time</dt><dd>About 1 minute per image</dd></div><div><dt>Evaluation results</dt><dd>XX% (placeholder)</dd></div><div><dt>Runs in the last 30 days</dt><dd>XX runs (placeholder)</dd></div></dl></section>'
 '<section class="store-sec"><h2>Data and privacy</h2><p>Only the images and standard you submit for this run are read. Data is isolated by account, never added to a public library and never used for training. It is kept for 30 days by default, then deleted automatically.</p></section>'
 '<section class="store-sec"><h2>What it doesn’t do</h2><p>It doesn’t edit images and doesn’t recognize materials yet. Compliance results rely only on the platform rule base and are not legal advice.</p></section>'
 '<section class="store-sec" style="border:0"><h2>Source</h2><p>Content review workbench, Sage’s “claims and content pre-check”</p></section>'
 '</div><aside class="store-aside"><div class="store-buy"><div class="store-buy__price"><b>10 credits</b><span>/ image · placeholder price</span></div>'
 '<p class="store-buy__note">You get a quote before each run. Credits are charged only for accepted deliverables;<br>you can appeal within 3 days of delivery.</p>'
 '<div class="store-buy__trial"><span>First free trial</span><b>5 images</b></div>'
 '<a class="button primary" href="store-run-upload-en.html">Sign in to try</a>ASIDE_CONNECT'
 '<p class="store-buy__hint">No Sage account? You can sign up on the sign-in page.</p></div>ASIDE_PANEL'
 '</aside></div></main>')
CONNECT_BTN = '<a class="button secondary" href="store-detail-copied-en.html">Connect other AI tools</a><p class="store-buy__sub">Copy one sentence and paste it into ChatGPT, Claude, Coze or another AI tool</p>'
CONNECT_DONE = '<a class="button secondary is-done" href="store-detail-en.html"><img src="icons/check2.svg" alt="">Copied</a>'
CONNECT_PANEL = ('<div class="store-connect"><div class="store-connect__head"><b>Copied. Paste it into your AI tool</b><a href="store-detail-en.html">Hide</a></div>'
 '<div class="store-connect__prompt">' + PROMPT + ' Use “' + WF_NAME + '” first.</div>'
 '<ol class="store-connect__steps"><li>Paste it into ChatGPT, Claude, Coze or another AI tool</li><li>On the first call, the tool shows an 8-character code</li><li>Sign in to Sage in your browser and confirm the code to start</li></ol>'
 '<p class="store-small">No need to sign in first. The MCP address will be on the For developers page once it opens.</p></div>')
page('store-detail-en.html', WF_NAME, detail.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''))
page('store-detail-copied-en.html', WF_NAME, detail.replace('ASIDE_CONNECT', CONNECT_DONE).replace('ASIDE_PANEL', CONNECT_PANEL))

HINT = '<p class="store-buy__hint">No Sage account? You can sign up on the sign-in page.</p>'
TRIAL_BOX = '<div class="store-buy__trial"><span>First free trial</span><b>5 images</b></div>'
d_trial = detail.replace('href="store-run-upload-en.html">Sign in to try', 'href="store-run-upload-en.html">Free trial').replace(HINT, '')
page('store-detail-trial-en.html', WF_NAME, d_trial.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''), user=True)
d_used = (detail.replace('<span>Try it free once (5 images); after that each run is charged by its quote.', '<span>Your first free trial is used up, so each run is now charged by its quote.')
 .replace(TRIAL_BOX, '<div class="store-buy__trial"><span>First free trial</span><b>Used up</b></div>')
 .replace('href="store-run-upload-en.html">Sign in to try', 'href="store-run-upload-paid-en.html">Use').replace(HINT, ''))
page('store-detail-used-en.html', WF_NAME, d_used.replace('ASIDE_CONNECT', CONNECT_BTN).replace('ASIDE_PANEL', ''), user=True)

# ---------- Detail in preparation: Viral video remake ----------
prep = ('<main id="main" class="page"><div class="store-crumb"><a href="store-en.html">Sage Store</a><span aria-hidden="true">/</span><a href="#">Social and ad creatives</a><span aria-hidden="true">/</span><span>Viral video remake</span></div>'
 '<div class="store-detail"><div>'
 '<div class="store-title"><h1>Viral video remake</h1><span class="store-chip is-prep">In preparation</span></div>'
 '<p class="store-lead">Give a viral video link from a marketing platform and your product details; get an ad video for your product that follows the original video’s structure.</p>PREP_STATUS'
 '<section class="store-sec"><h2>Outcome unit and price</h2><dl class="store-kv"><div><dt>Outcome unit</dt><dd>One video</dd></div><div><dt>Cost per run</dt><dd>300 credits / video (placeholder price)</dd></div><div><dt>Pricing type</dt><dd>Per deliverable</dd></div></dl></section>'
 '<section class="store-sec"><h2>What you provide</h2><ul><li>A reference video link: you have the right to use it, or you only borrow its structure</li><li>Product images, details and main selling points</li><li>Ad platform and language</li><li>Remake scenario (pick one): product shots, brand film, influencer remix, live-action footage, brand vlog</li></ul><p class="store-small" style="margin-top:8px">Before you pay, we check that the link opens and that its length is within the supported range.</p></section>'
 '<section class="store-sec"><h2>Deliverable</h2><p>One video that follows the reference video’s structure with every frame remade (MP4, 9:16 by default), plus a storyboard and structure notes. A sample comes with the trial.</p></section>'
 '<section class="store-sec"><h2>Outcome definition</h2><div class="store-four"><div><span>One run</span><p>One remade video</p></div><div><span>Not charged</span><p>The reference link won’t open or its length is out of range, so it’s returned; or the video won’t play or its length is wrong</p></div><div><span>Usage rights</span><p>You confirm you may use the reference video, or you only borrow its structure; every frame is remade</p></div><div><span>How to appeal</span><p>Appeal on the result page within 3 days of delivery; we reply within 2 business days</p></div></div></section>'
 '<section class="store-sec"><h2>Related workflow</h2><div class="store-two"><div><span>Product storyboard · In preparation</span><p>From product details and selling points only, deliver a full video kit: storyboard with reference frames, six product views and a 15s video</p><small>Shares one video engine with Viral video remake</small></div></div></section>'
 '<section class="store-sec"><h2>What it doesn’t do</h2><p>It doesn’t copy or cut footage from the original video.</p></section>'
 '<section class="store-sec" style="border:0"><h2>Source</h2><p>Video engine (SV-Agent), shared with Product storyboard</p></section>'
 '</div><aside class="store-aside"><div class="store-buy"><div class="store-buy__price"><b>300 credits</b><span>/ video · placeholder price</span></div>'
 '<p class="store-buy__note">In preparation: no trial, quotes or AI tool connection yet.<br>Register interest and we’ll let you know when it’s listed.</p>PREP_BTN</div></aside></div></main>')
PREP_STATUS = '<div class="store-status"><img src="icons/info-circle.svg" alt=""><span><b style="color:#202b38;font-weight:500">In preparation: </b>you can’t try it or get a quote yet. Register interest and we’ll let you know when it’s listed.</span></div>'
PREP_DONE = '<div class="store-status"><img src="icons/check2.svg" alt=""><span><b style="color:#202b38;font-weight:500">Your request has been recorded. </b>This workflow is in preparation. When it’s listed, we’ll text your bound phone, or email your sign-up address if no phone is bound.</span></div>'
page('store-detail-prep-en.html', 'Viral video remake', prep.replace('PREP_STATUS', PREP_STATUS).replace('PREP_BTN', '<label class="store-notify"><input type="checkbox" checked><span>Notify me when it’s listed<small>By text to your bound phone, or by email to your sign-up address if no phone is bound.</small></span></label><a class="button primary" href="store-detail-prep-done-en.html">Register interest</a><p class="store-buy__hint">If you’re not signed in, sign in first and you’ll come back here to finish.</p>'))
page('store-detail-prep-done-en.html', 'Viral video remake', prep.replace('PREP_STATUS', PREP_DONE).replace('PREP_BTN', '<span class="button secondary is-done" aria-disabled="true"><img src="icons/check2.svg" alt="">Interest registered</span><p class="store-buy__hint">We’ll let you know when it’s listed.</p>'), user=True)
PREP_DONE_QUIET = '<div class="store-status"><img src="icons/check2.svg" alt=""><span><b style="color:#202b38;font-weight:500">Your request has been recorded. </b>This workflow is in preparation.</span></div>'
page('store-detail-prep-updates-off-en.html', 'Viral video remake', prep.replace('PREP_STATUS', PREP_STATUS).replace('PREP_BTN', '<label class="store-notify"><input type="checkbox" checked><span>Notify me when it’s listed<small>By text to your bound phone, or by email to your sign-up address if no phone is bound.</small></span></label><p class="store-buy__hint">You’ve turned off “Product updates”, so we can’t notify you when it’s listed. <a href="#">Turn it on in Settings</a></p><a class="button primary" href="store-detail-prep-done-en.html">Register interest</a><p class="store-buy__hint">If you’re not signed in, sign in first and you’ll come back here to finish.</p>'), user=True)
page('store-detail-prep-done-quiet-en.html', 'Viral video remake', prep.replace('PREP_STATUS', PREP_DONE_QUIET).replace('PREP_BTN', '<span class="button secondary is-done" aria-disabled="true"><img src="icons/check2.svg" alt="">Interest registered</span>'), user=True)

# ---------- MP03 Run + MP08 Result ----------
STEPS = ['Upload', 'Confirm quote', 'Review', 'Deliver & accept']
def steps(cur):
    out = []
    for i, s in enumerate(STEPS):
        cls = 'is-done' if i < cur else ('is-cur' if i == cur else '')
        out.append('<div class="' + cls + '"><i>' + ('✓' if i < cur else str(i + 1)) + '</i>' + s + '</div>')
    return '<div class="store-steps">' + ''.join(out) + '</div>'

def runhead(sub, trial=True):
    return ('<div class="store-crumb"><a href="store-en.html">Sage Store</a><span aria-hidden="true">/</span><a href="store-detail-en.html">' + WF_NAME + '</a><span aria-hidden="true">/</span><span>' + sub + '</span></div>'
            '<div class="store-title is-run" style="margin-bottom:20px"><h1>' + WF_NAME + '</h1>' + ('<span class="store-chip is-free">First free trial</span>' if trial else '') + '</div>')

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
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">Balance</h3>'
            '<div class="store-count"><b>4,200</b><span>credits</span></div><a class="store-balance-link" href="billing-en.html#credits">View balance and top-ups<img src="icons/chevron-right.svg" alt=""></a>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">First-time free trial: 5 images, used on this run</li><li><img src="icons/check2.svg" alt="">Credits are charged only for accepted deliverables; failed runs are free, and a cancelled run is charged only for accepted images already reviewed</li><li><img src="icons/check2.svg" alt="">Appeal within 3 days of delivery</li></ul></div></div>' + extra + '</aside>')

upload = ('<main id="main" class="page">' + runhead('Web run') + steps(0) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Upload images to review</h2><p>Up to 20; png, jpg or webp, each under 20 MB</p></div></div><div class="store-panel__body">'
 '<div class="store-drop"><img src="icons/file-earmark-text.svg" alt="" width="22" style="opacity:.6"><b>Drag images here, or click to choose files</b><span>5 selected, 2.4 MB in total</span></div>' + thumbs(['<span>Format OK</span>'] * 5) +
 '<div class="store-field"><span>Category <small>(required)</small></span><div class="store-opts"><span class="store-opt is-on"><i></i>Breast pumps</span><span class="store-opt"><i></i>Baby products</span><span class="store-opt"><i></i>Other</span></div></div>'
 '<div class="store-field"><span>Review standard</span><div class="store-opts"><span class="store-opt is-on"><i></i>Platform general standard</span><span class="store-opt"><i></i>Upload my standard with this order</span><span class="store-opt is-off" aria-disabled="true"><i></i>Choose from company knowledge <span class="store-chip">Coming soon</span></span></div></div>'
 '</div><div class="store-panel__foot"><span class="grow">Getting a quote is free; quotes are valid for 30 minutes</span><a class="button secondary" href="store-detail-en.html">Back to details</a><a class="button primary" href="store-run-quote-en.html">Get a quote</a></div></div>' + side_account() + '</div></main>')
page('store-run-upload-en.html', 'Upload', upload, user=True)

quote = ('<main id="main" class="page">' + runhead('Web run') + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Confirm the quote</h2><p>The review starts after you confirm</p></div></div><div class="store-panel__body">'
 '<dl class="store-quote"><dt>Deliverable</dt><dd>One review report per image, plus a summary sheet</dd>'
 '<dt>Basis</dt><dd>Content review rule base v0.3 · No company knowledge attached; the platform general standard applies</dd>'
 '<dt>Estimated cost</dt><dd>First free trial of 5 images: 0 credit this time (regular price 10 credits / image, 50 credits in total · placeholder price)</dd>'
 '<dt>Credits</dt><dd>Balance 4,200 credits<small>Credits are charged only for accepted deliverables; you can appeal within 3 days of delivery</small></dd>'
 '<dt>Quote valid</dt><dd>30 minutes</dd></dl>'
 '</div><div class="store-panel__foot"><span class="grow">Failed runs, runs cancelled before they start and empty deliveries are not charged</span><a class="button secondary" href="store-run-upload-en.html">Go back and edit</a><a class="button primary" href="store-run-running-en.html">Confirm and start review</a></div></div>' + side_account() + '</div></main>')
page('store-run-quote-en.html', 'Confirm quote', quote, user=True)

rows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>' + st + '</span></div>' for s, n, st in zip(IMG, NAMES, ['Done', 'Done', 'Reviewing…', 'Queued', 'Queued']))
running = ('<main id="main" class="page">' + runhead('Web run') + steps(2) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Reviewing image 3/5</h2><p>About 1 minute per image. You can leave this page; the result will be in Run history when it’s done</p></div></div><div class="store-panel__body">'
 '<div class="store-progress"><i></i></div><p class="store-small">2 done · about 3 minutes left</p><div class="store-runlist">' + rows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">If you cancel, the 2 reviewed images are still delivered and charged if accepted; the 3 not yet reviewed are not charged</span><a class="button secondary" href="store-run-cancelled-en.html">Cancel run</a></div></div>' + side_account() + '</div></main>')
page('store-run-running-en.html', 'Reviewing', running, user=True)

crows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>' + st + '</span></div>' for s, n, st in zip(IMG, NAMES, ['Done · report delivered', 'Done · report delivered', 'Cancelled · not charged', 'Cancelled · not charged', 'Cancelled · not charged']))
cancelled = ('<main id="main" class="page">' + runhead('Web run') + steps(3) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Cancelled · 2/5 reviewed</h2><p>Review stopped as you asked. The 2 reviewed images (main-01, main-02) are still delivered with reports and charged if accepted; the 3 not yet reviewed are not charged, and the reserved credits have been returned.</p></div><div class="store-panel__tools"><span class="store-chip is-prep">Cancelled · 2 delivered</span></div></div><div class="store-panel__body">'
 '<div class="store-runlist" style="margin-top:0">' + crows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">This was a first free trial, so no credits are charged</span><a class="button secondary" href="store-run-upload-en.html">Review another batch</a><a class="button primary" href="store-run-cancelled-report-en.html">View 2 reports</a></div></div>' + side_account() + '</div></main>')
page('store-run-cancelled-en.html', 'Cancelled', cancelled, user=True)

# 13.2 states on a paid run: the first free trial is used up, 10 credits / image (placeholder price).
def side_paid(balance):
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">Balance</h3>'
            '<div class="store-count"><b>' + balance + '</b><span>credits</span></div><a class="store-balance-link" href="billing-en.html#credits">View balance and top-ups<img src="icons/chevron-right.svg" alt=""></a>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">First free trial used up; this run is charged at 10 credits / image (placeholder price)</li><li><img src="icons/check2.svg" alt="">Credits are charged only for accepted deliverables; failed runs are free, and a cancelled run is charged only for accepted images already reviewed</li><li><img src="icons/check2.svg" alt="">Appeal within 3 days of delivery</li></ul></div></div></aside>')

short = ('<main id="main" class="page">' + runhead('Web run', trial=False) + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Confirm the quote</h2><p>Your balance does not cover this quote; top up to start the review</p></div></div><div class="store-panel__body">'
 '<dl class="store-quote"><dt>Deliverable</dt><dd>One review report per image, plus a summary sheet</dd>'
 '<dt>Basis</dt><dd>Content review rule base v0.3 · No company knowledge attached; the platform general standard applies</dd>'
 '<dt>Estimated cost</dt><dd>50 credits, at most 50 credits (10 credits / image × 5 images · placeholder price)</dd>'
 '<dt>Credits</dt><dd>Balance 20 credits<small>Credits are charged only for accepted deliverables; you can appeal within 3 days of delivery</small></dd>'
 '<dt>Quote valid</dt><dd>30 minutes</dd></dl>'
 '<div class="store-status is-warn"><img src="icons/info-circle.svg" alt=""><span><b style="font-weight:500">Not enough credits: this needs 50 credits and the balance is 20.</b> Come back to this page after topping up; the quote is valid for 30 minutes.</span></div>'
 '</div><div class="store-panel__foot"><span class="grow">The review cannot start until your balance covers the quote; getting a quote is free</span><a class="button secondary" href="store-run-upload-en.html">Go back and edit</a><a class="button primary" href="billing-en.html#credits">Top up</a></div></div>' + side_paid('20') + '</div></main>')
page('store-run-short-en.html', 'Not enough credits', short, user=True)

frows = ''.join('<div><div class="store-pic"><img src="' + s + '" alt=""></div><div>' + n + '</div><span>Not finished · not charged</span></div>' for s, n in zip(IMG, NAMES))
failed = ('<main id="main" class="page">' + runhead('Web run', trial=False) + steps(2) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Run failed · no results</h2><p>The review service did not respond, so none of the 5 images were reviewed and no reports are delivered. The 50 reserved credits have been returned in full.</p></div><div class="store-panel__tools"><span class="store-chip is-bad">Run failed</span></div></div><div class="store-panel__body">'
 '<div class="store-runlist" style="margin-top:0">' + frows + '</div>'
 '</div><div class="store-panel__foot"><span class="grow">Retry starts again with the same images and settings and reserves 50 credits again</span><a class="button secondary" href="store-detail-en.html">Back to details</a><a class="button primary" href="store-run-running-en.html">Retry</a></div></div>' + side_paid('4,200') + '</div></main>')
page('store-run-failed-en.html', 'Run failed', failed, user=True)

upload_paid = (upload.replace(runhead('Web run'), runhead('Web run', trial=False)).replace(side_account(), side_paid('20'))
 .replace('href="store-run-quote-en.html"', 'href="store-run-short-en.html"').replace('href="store-detail-en.html">Back to details', 'href="store-detail-used-en.html">Back to details'))
page('store-run-upload-paid-en.html', 'Upload', upload_paid, user=True)

def finding(no, cls, title, basis, cat, verdict, vcls):
    return ('<div class="store-find"><i class="' + cls + '">' + no + '</i><div><b>' + title + '</b><small>' + basis + '</small></div><span class="store-find__meta">' + cat + '<span class="store-chip ' + vcls + '">' + verdict + '</span></span></div>')
report = ('<div class="store-panel"><div class="store-panel__head"><div><h2>Content review report · 5 images</h2><p>' + WF_NAME + ' · Delivered Dec 2, 10:42</p></div><div class="store-panel__tools"><span class="store-chip is-unknown">Fail 2 · Undetermined 1 · Not charged 1</span><a class="button secondary" href="#">Download summary</a></div></div><div class="store-panel__body">'
 '<div class="store-dims"><span>Legal <b class="has">1</b></span><span>Wording <b class="has">1</b></span><span>Platform rules <b>0</b></span><span>Design basics <b class="has">1</b></span><span>North American culture <b>Not covered yet</b></span></div>'
 + thumbs(['<b>2 issues</b>', '<span>Pass</span>', '<b class="is-unknown">1 issue</b>', '<span>Pass</span>', '<b class="is-unknown">Not charged</b>'], sel=0, pins=True) +
 '<div class="store-finds">'
 + finding('1', '', 'Main image claims “medical grade” without proof of certification', 'main-01 · Basis: scenario rule LG-012 · platform rules', 'Legal', 'Fail', 'is-bad')
 + finding('2', '', '“100% painless” is an absolute claim', 'main-01 · Basis: scenario rule WD-031', 'Wording', 'Fail', 'is-bad')
 + finding('3', 'is-unknown', 'Distance from the warm light to the baby’s head: no reference object in the image, can’t be measured', 'scene-03 · Basis: scenario rule DS-V07 · at least 1 m', 'Design basics', 'Undetermined', 'is-unknown')
 + finding('4', 'is-unknown', 'Image too dark to read text or details; no review result for this image', 'detail-05 · Found unusable during the run', 'Input', 'Unusable · not charged', 'is-unknown')
 + '</div><div class="store-report__foot"><a class="store-fold" href="#">Show 21 passed items<img src="icons/chevron-down.svg" alt=""></a><span>Based on the platform rule base; not legal advice</span></div></div></div>')

def settle(appealed=False):
    if not appealed:
        return ('<div class="store-panel store-settle"><div class="store-panel__body"><h3>Delivery and appeal</h3><p class="store-small">First free trial · no credits charged<br>Appeal by Dec 5, 10:42</p>'
                '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">One review report delivered for each of 4 images; detail-05 was unusable and not charged</li><li><img src="icons/check2.svg" alt="">Basis: content review rule base v0.3 · no company knowledge · 0 overrides</li></ul>'
                '<div style="margin-top:18px"><a class="button primary" href="#">Accept delivery</a><a class="button secondary" href="store-run-appeal-en.html">Appeal</a></div>'
                '<p class="store-small" style="margin-top:10px">Accepting ends the appeal period early</p></div></div>'
                '<div class="store-next"><a href="#"><div>Connect other AI tools<span>Copy one sentence into ChatGPT, Claude, Coze or another AI tool to call it</span></div><img src="icons/chevron-right.svg" alt=""></a>'
                '<a href="store-run-upload-en.html"><div>Review another batch<span>10 credits / image · balance 4,200 credits</span></div><img src="icons/chevron-right.svg" alt=""></a></div>')
    return ('<div class="store-panel store-settle"><div class="store-panel__body"><div style="display:flex;justify-content:space-between;align-items:center"><h3>Delivery and appeal</h3><span class="store-chip is-unknown">Under appeal</span></div>'
            '<p class="store-small">Submitted · our team decides within 2 business days</p>'
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">One review report delivered for each of 4 images; detail-05 was unusable and not charged</li><li class="is-todo"><i></i>Appeal: scene-03, item 3 “Undetermined” can be determined</li></ul>'
            '<a class="button secondary" href="#" style="margin-top:18px">Add materials</a>'
            '<p class="store-small" style="margin-top:10px">No credits were charged for this run; the decision will include the reason</p></div></div>')

delivered = ('<main id="main" class="page">' + runhead('Result') + steps(3) + '<div class="store-run"><div>' + report + '</div><aside class="store-aside">' + settle() + '</aside></div></main>')
page('store-run-delivered-en.html', 'Review result', delivered, user=True)

CLIP = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M4.5 3a2.5 2.5 0 0 1 5 0v9a1.5 1.5 0 0 1-3 0V5a.5.5 0 0 1 1 0v7a.5.5 0 0 0 1 0V3a1.5 1.5 0 1 0-3 0v9a2.5 2.5 0 0 0 5 0V5a.5.5 0 0 1 1 0v7a3.5 3.5 0 1 1-7 0z"/></svg>'
appeal_dialog = ('<dialog class="store-dialog" id="store-appeal" aria-labelledby="appeal-title"><button type="button" class="store-dialog__close" aria-label="Close">×</button><div class="store-panel__head"><div><h2 id="appeal-title" tabindex="-1">Appeal this delivery</h2><p>' + WF_NAME + ' · Appeal by Dec 5, 10:42. Each run can be appealed once; you can add materials afterwards. This was a first free trial, so no credits were charged.</p></div></div><div class="store-panel__body">'
 '<div class="store-field" role="group" aria-labelledby="appeal-units" style="margin-top:0"><span id="appeal-units">Which images</span><div class="store-opts"><span class="store-opt sq"><i></i>main-01.jpg</span><span class="store-opt sq"><i></i>main-02.jpg</span><span class="store-opt sq is-on"><i></i>scene-03.jpg</span><span class="store-opt sq"><i></i>scene-04.jpg</span><span class="store-opt sq"><i></i>detail-05.jpg</span></div></div>'
 '<div class="store-field" role="group" aria-labelledby="appeal-item"><span id="appeal-item">Which outcome definition was missed</span><div class="store-opts"><span class="store-opt is-on"><i></i>Wrong result</span><span class="store-opt"><i></i>Missed issue</span><span class="store-opt"><i></i>Wrong basis cited</span><span class="store-opt"><i></i>Report won’t open</span><span class="store-opt"><i></i>Other</span></div><small class="store-hint">A reason is required for Other</small></div>'
 '<div class="store-field"><label for="appeal-reason">Reason</label><textarea id="appeal-reason">Item 3: the crib in the image is a reference object, so the distance can be measured. It should not be marked Undetermined.</textarea><button type="button" class="store-attach">' + CLIP + 'Attach image</button></div>'
 '</div><div class="store-panel__foot"><span class="grow">This appeal: scene-03.jpg · item 3 · wrong result</span><a class="button secondary" href="store-run-delivered-en.html">Cancel</a><a class="button primary" href="store-run-appealed-en.html">Submit appeal</a></div></dialog>')
page('store-run-appeal-en.html', 'Appeal', delivered, user=True, extra=appeal_dialog)

appealed = ('<main id="main" class="page">' + runhead('Result') + steps(3) + '<div class="store-run"><div>' + report + '</div><aside class="store-aside">' + settle(True) + '</aside></div></main>')
page('store-run-appealed-en.html', 'Under appeal', appealed, user=True)

report2 = ('<div class="store-panel"><div class="store-panel__head"><div><h2>Content review report · 2 images</h2><p>' + WF_NAME + ' · Run cancelled; the 2 reviewed images are delivered · Delivered Dec 2, 10:42</p></div><div class="store-panel__tools"><span class="store-chip is-unknown">Fail 2</span><a class="button secondary" href="#">Download summary</a></div></div><div class="store-panel__body">'
 '<div class="store-dims"><span>Legal <b class="has">1</b></span><span>Wording <b class="has">1</b></span><span>Platform rules <b>0</b></span><span>Design basics <b>0</b></span><span>North American culture <b>Not covered yet</b></span></div>'
 + thumbs(['<b>2 issues</b>', '<span>Pass</span>'], sel=0, pins=True, count=2) +
 '<div class="store-finds">'
 + finding('1', '', 'Main image claims “medical grade” without proof of certification', 'main-01 · Basis: scenario rule LG-012 · platform rules', 'Legal', 'Fail', 'is-bad')
 + finding('2', '', '“100% painless” is an absolute claim', 'main-01 · Basis: scenario rule WD-031', 'Wording', 'Fail', 'is-bad')
 + '</div><div class="store-report__foot"><a class="store-fold" href="#">Show 9 passed items<img src="icons/chevron-down.svg" alt=""></a><span>Based on the platform rule base; not legal advice</span></div></div></div>')
settle2 = ('<div class="store-panel store-settle"><div class="store-panel__body"><h3>Delivery and appeal</h3><p class="store-small">First free trial · no credits charged<br>Appeal by Dec 5, 10:42</p>'
 '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">Run cancelled: one review report delivered for each of main-01 and main-02; the 3 images not reviewed are not charged</li><li><img src="icons/check2.svg" alt="">Basis: content review rule base v0.3 · no company knowledge · 0 overrides</li></ul>'
 '<div style="margin-top:18px"><a class="button primary" href="#">Accept delivery</a><a class="button secondary" href="#">Appeal</a></div>'
 '<p class="store-small" style="margin-top:10px">Accepting ends the appeal period early</p></div></div>'
 '<div class="store-next"><a href="store-run-upload-en.html"><div>Review another batch<span>10 credits / image · balance 4,200 credits</span></div><img src="icons/chevron-right.svg" alt=""></a></div>')
page('store-run-cancelled-report-en.html', 'Review result', '<main id="main" class="page">' + runhead('Result') + steps(3) + '<div class="store-run"><div>' + report2 + '</div><aside class="store-aside">' + settle2 + '</aside></div></main>', user=True)

# ---------- 13.2 business account short of credits (Teams: own seat credits first, then shared; members cannot top up) ----------
def side_biz(avail, seat, shared, admin=False, cap=None):
    pool = ('<li><img src="icons/check2.svg" alt="">Your shared-credit limit set by an admin: ' + cap + ' credits used this cycle</li>') if cap else ''
    act = ('<a class="store-balance-link" href="billing-en.html#credits">Buy more<img src="icons/chevron-right.svg" alt=""></a>' if admin
           else '<p class="store-small">Top-ups and add-ons are handled by a business admin</p>')
    return ('<aside class="store-aside"><div class="store-panel"><div class="store-panel__body"><h3 style="font-size:16px;font-weight:500;color:#202b38">Available · 众妙之门 · Business</h3>'
            '<div class="store-count"><b>' + avail + '</b><span>credits</span></div><p class="store-small">Your seat ' + seat + ' · Shared ' + shared + '</p>' + act +
            '<ul class="store-checks"><li><img src="icons/check2.svg" alt="">Your seat credits are used first, then shared business credits</li>' + pool +
            '<li><img src="icons/check2.svg" alt="">Credits are charged only for accepted deliverables. Failed runs are free; a cancelled run is charged only for accepted images already reviewed</li><li><img src="icons/check2.svg" alt="">You can appeal within 3 days of delivery</li></ul></div></div></aside>')

def biz_short(fn, role, warn, side, btn):
    body = ('<main id="main" class="page">' + runhead('Web run', trial=False) + steps(1) + '<div class="store-run"><div class="store-panel"><div class="store-panel__head"><div><h2>Confirm the quote</h2><p>The business account does not have enough credits for this quote, so the review cannot start yet</p></div></div><div class="store-panel__body">'
            '<dl class="store-quote"><dt>Billing account</dt><dd>众妙之门 · Business · ' + role + '</dd><dt>Deliverable</dt><dd>One review report per image, plus a summary sheet</dd>'
            '<dt>Basis</dt><dd>Content review rule base v0.3 · No company knowledge attached; the platform general standard applies</dd>'
            '<dt>Estimated cost</dt><dd>50 credits, at most 50 credits (10 credits / image × 5 · placeholder price)</dd>'
            '<dt>Quote valid</dt><dd>30 minutes</dd></dl>'
            '<div class="store-status is-warn" role="alert"><img src="icons/info-circle.svg" alt=""><span>' + warn + '</span></div>'
            '</div><div class="store-panel__foot"><span class="grow">The review cannot start without enough credits; getting a quote is free</span><a class="button secondary" href="store-run-upload-paid-en.html">Go back and edit</a>' + btn + '</div></div>' + side + '</div></main>')
    page(fn, 'Not enough credits', body, user=True)

DIS = '<span class="button primary is-disabled" aria-disabled="true">Confirm and start review</span>'
biz_short('store-run-short-biz-en.html', 'Member',
          '<b style="font-weight:500">Not enough shared business credits: this needs 50 credits.</b> Your seat has 0 credits left and the shared balance is 30 credits. Ask a business admin to buy more, then come back to this page.',
          side_biz('30', '0', '30'), DIS)
biz_short('store-run-short-biz-cap-en.html', 'Member',
          '<b style="font-weight:500">You have used your shared-credit limit for this cycle (500 / 500 credits).</b> Your seat has 0 credits left. Ask a business admin to raise your limit.',
          side_biz('0', '0', '6,000', cap='500 / 500'), DIS)
biz_short('store-run-short-biz-admin-en.html', 'Admin',
          '<b style="font-weight:500">Not enough shared business credits: this needs 50 credits.</b> Your seat has 0 credits left and the shared balance is 30 credits. Come back to this page after buying more; the quote is valid for 30 minutes.',
          side_biz('30', '0', '30', admin=True), '<a class="button primary" href="billing-en.html#credits">Buy more</a>')
print('done')

