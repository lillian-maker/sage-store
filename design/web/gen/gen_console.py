# -*- coding: utf-8 -*-
# Sage Store pages for MP04, MP05, MP10 (Store frame from gen_store.py / gen_store_en.py) and the account-area pages
# for API keys, runs, acceptance & appeals and usage (frame of the official profile.html: r-nav + .sage-profile layout).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('STORE_OUT') or os.path.join(HERE, '..', 'pages')

def load(path):
    ns = {'__file__': path}
    exec(open(path, encoding='utf-8').read().split('\n# ---------- ')[0], ns)
    return ns
SZH, SEN = load(os.path.join(HERE, 'gen_store.py')), load(os.path.join(HERE, 'gen_store_en.py'))
LANG = 'zh'
def T(z, e): return e if LANG == 'en' else z
def F(name): return name + ('-en' if LANG == 'en' else '') + '.html'
def S(): return SEN if LANG == 'en' else SZH

def store_page(name, title, body, user=True, extra=''):
    fn = F(name)
    S()['page'](fn, title, body, user=user, extra=extra)

PROMPT = lambda: S()['PROMPT']
WFN = lambda: T('工业级内容审核', 'Industrial-grade content review')
KEY_CLAUDE = 'sk-sage-ac01-ab12' + '…9f3c'
def mono(s): return '<code class="store-mono">' + s + '</code>'
def chip(text, cls=''): return '<span class="store-chip ' + cls + '">' + text + '</span>'
def icon(name, w=16): return '<img class="ui-icon" src="icons/' + name + '.svg" alt="" width="' + str(w) + '" height="' + str(w) + '">'

# ---------------------------------------------------------------- MP04
def tabs(cur):
    items = [('store', T('全部工作流', 'All workflows')), ('#', T('按场景', 'By scenario')), ('store-developers', T('开发者接入', 'For developers'))]
    out = ''
    for key, label in items:
        href = '#' if key == '#' else F(key)
        out += '<a href="' + href + '"' + (' aria-current="page"' if key == cur else '') + '>' + label + '</a>'
    return '<div class="store-tabs">' + out + '</div>'

def store_head():
    return ('<div class="store-head"><div><span class="eyebrow">SAGE STORE</span><h1>' + T('按结果付费的出海工作流', 'Pay-per-outcome commerce workflows') + '</h1></div>'
            '<div class="store-head__actions"><a class="button secondary" href="#"><img class="ui-icon" src="icons/copy.svg" alt="" width="16">' + T('复制一句提示词', 'Copy the one-line prompt') + '</a></div></div>')

def copybox(label, value, btn):
    return ('<div class="store-prompt"><div class="store-prompt__row"><span>' + label + '</span><a href="#">' + icon('copy', 14) + btn + '</a></div><div>' + value + '</div></div>')

def table(cols, rows, cls=''):
    h = ''.join('<th scope="col">' + c + '</th>' for c in cols)
    b = ''.join('<tr>' + ''.join('<td data-label="' + c + '"><div>' + v + '</div></td>' for c, v in zip(cols, r)) + '</tr>' for r in rows)
    return '<div class="profile-business-table-wrap is-stack ' + cls + '" tabindex="0" role="region" aria-label="' + ' / '.join(cols) + '"><table class="profile-business-table"><thead><tr>' + h + '</tr></thead><tbody>' + b + '</tbody></table></div>'

def developers():
    dirs = [('start', T('快速开始', 'Quick start')), ('auth', T('授权方式', 'Authorization')), ('tools', T('工具说明', 'Tools')), ('errors', T('错误码', 'Error codes')), ('example', T('示例对话', 'Example conversation'))]
    nav = '<nav class="store-doc__dir" aria-label="' + T('本页目录', 'On this page') + '"><b>' + T('本页目录', 'On this page') + '</b>' + ''.join('<a href="#' + k + '"' + (' aria-current="true"' if i == 0 else '') + '>' + v + '</a>' for i, (k, v) in enumerate(dirs)) + '</nav>'
    tools = [
        ('sage_search', T('找当前 Key 可用的工作流', 'Find workflows available to <span class="store-nw">this key</span>'), T('关键词、场景', 'Keywords, scenario'), T('编号、名称、结果单位、<span class="store-nw">单价、是否可用</span>', 'ID, name, result unit, unit price, availability')),
        ('sage_describe', T('读工作流的输入、交付物、结果定义和所用场景知识', 'Read inputs, deliverables, result definition and scenario knowledge'), T('工作流编号', 'Workflow ID'), T('输入格式、样例链接、<span class="store-nw">不收费情形、申诉期</span>', 'Input format, sample link, no-charge cases, appeal window')),
        ('sage_upload', T('上传本次运行的输入文件', 'Upload input files for this run'), T('文件', 'File'), T('文件编号、过期时间', 'File ID, expiry')),
        ('sage_quote', T('报价', 'Get a quote'), T('工作流编号、输入', 'Workflow ID, inputs'), T('报价编号、预计消耗、最多消耗、有效期；超出单次上限时给网页确认链接', 'Quote ID, estimate, maximum, validity; a web confirmation link when over the per-run limit')),
        ('sage_run', T('按报价发起运行', 'Start a run from a quote'), T('报价编号、幂等键', 'Quote ID, <span class="store-nw">idempotency key</span>'), T('运行编号、状态、预留的 credits', 'Run ID, status, reserved credits')),
        ('sage_provide_input', T('补充输入后继续运行', 'Provide missing input and continue'), T('运行编号、<span class="store-nw">补充内容</span>', 'Run ID, input'), T('新状态', 'New status')),
        ('sage_get_run', T('查状态、取交付物', 'Check status and fetch deliverables'), T('运行编号', 'Run ID'), T('进度、交付物链接、出处、实际扣的 credits、申诉截止时间', 'Progress, deliverable links, sources, credits charged, appeal deadline')),
        ('sage_accept', T('确认验收，提前结束申诉期', 'Accept and close the appeal window early'), T('运行编号', 'Run ID'), T('验收结果', 'Acceptance result')),
        ('sage_appeal', T('提交申诉', 'Submit an appeal'), T('运行编号、单位、条目、理由', 'Run ID, units, item, reason'), T('申诉编号', 'Appeal ID')),
        ('sage_balance', T('查余额和预算', 'Check balance and budgets'), T('无', 'None'), T('余额、本月预算、已用、单次上限', 'Balance, monthly budget, used, per-run limit')),
    ]
    errs = [
        ('INSUFFICIENT_CREDITS', T('credits 不足，需要 48 credits，当前余额 20 credits', 'Not enough credits: this needs 48 credits and the balance is 20')),
        ('BUDGET_BLOCKED', T('这把 Key 本月预算已用完（500 / 500 credits）', 'This key has used its monthly budget (500 / 500 credits)')),
        ('ACCOUNT_BUDGET_BLOCKED', T('账户本月总预算已用完（2,000 / 2,000 credits）', 'The account has used its monthly total budget (2,000 / 2,000 credits)')),
        ('NEEDS_WEB_CONFIRM', T('这次预计 150 credits，超出单次上限 100 credits，需要你在网页确认', 'This run is estimated at 150 credits, over the per-run limit of 100. Confirm it on the web')),
        ('WORKFLOW_NOT_ENABLED', T('这个工作流还没开通给当前 Key', 'This workflow is not enabled for the current key')),
        ('WORKFLOW_NOT_READY', T('这个工作流正在准备，暂不能报价，请到网页登记需求', 'This workflow is in preparation and cannot be quoted yet. Sign up for it on the web page')),
        ('WORKFLOW_UNAVAILABLE', T('这个工作流已下架，不再接受新报价', 'This workflow has been retired and accepts no new quotes')),
        ('INPUT_INVALID', T('第 3 张图无法读取（格式<span class="store-nw">不支持），不计费</span>', 'Image 3 cannot be read (unsupported format) and is not charged')),
        ('NEED_INPUT', T('还需要：品类', 'Still needed: category')),
        ('QUOTE_EXPIRED', T('报价已过期，请重新报价', 'The quote expired. Get a new quote')),
        ('TRIAL_USED', T('你已用过这条工作流的首次免费试用', 'You have already used the free first trial for this workflow')),
        ('APPEAL_WINDOW_CLOSED', T('已过验收期，不能申诉', 'The acceptance window has closed. Appeals are no longer possible')),
        ('POLICY_REDLINE_BLOCKED', T('你的要求与平台政策冲突，未按此项执行，并附政策原文', 'Your request conflicts with platform policy and was not carried out. The policy text is attached')),
        ('KEY_INVALID', T('Key 无效、过期或已吊销', 'The key is invalid, expired or revoked')),
        ('KEY_LIMIT_REACHED', T('这个账户已有 20 把 Key，请<span class="store-nw">先吊销不用的</span>', 'This account already has 20 keys. Revoke unused keys first')),
        ('RATE_LIMITED', T('请求太频繁，请 30 秒后再试', 'Too many requests. Try again in 30 seconds')),
    ]
    you, agent = T('你', 'You'), T('智能体', 'Agent')
    chat = [
        (you, T('帮我审核这 15 张主图，品类是吸奶器。', 'Review these 15 product images. The category is breast pumps.')),
        (agent, T('我会用 Sage Store 的“工业级内容审核”。预计消耗 150 credits，最多 150 credits（10 credits / 图 × 15 张）。按平台通用规范审核，没有挂载企业知识。这次超出了单次上限 100 credits，请在网页确认：sagegogo.com/confirm/Q8K2M4', 'I will use “Industrial-grade content review” from Sage Store. Estimated 150 credits, at most 150 credits (10 credits / image × 15). It follows the platform default rules; no company knowledge is attached. This is over the per-run limit of 100 credits, so please confirm it on the web: sagegogo.com/confirm/Q8K2M4')),
        (you, T('已确认。', 'Confirmed.')),
        (agent, T('已交付 15 份审核报告，实际扣 150 credits。12 月 5 日 11:05 前可以申诉。', '15 review reports delivered. 150 credits charged. You can appeal until Dec 5, 11:05.')),
    ]
    body = ('<main id="main" class="page">' + store_head() + tabs('store-developers') + '<div class="store-doc">' + nav + '<article>'
        '<section class="store-sec" id="start" style="padding-top:0"><h2>' + T('快速开始', 'Quick start') + '</h2><p>' + T('把下面这句话粘贴到 ChatGPT、Claude、扣子等 AI 工具里，它会读取安装说明并完成接入。提示词里没有 Key，不用先登录。', 'Paste this sentence into ChatGPT, Claude, Coze or another AI tool. It reads the install guide and connects itself. The prompt contains no key, and you do not need to sign in first.') + '</p>'
        + '<div class="store-mt">' + copybox(T('一句提示词', 'One-line prompt'), PROMPT(), T('复制', 'Copy')) + '</div>'
        + '<div class="store-mt">' + copybox(T('MCP 地址（需要 Key）', 'MCP address (key required)'), mono('https://store.sagegogo.com/mcp/v1'), T('复制', 'Copy')) + '</div>'
        + '<p class="store-small store-mt">' + T('MCP 地址对外开放后可用，当前为内部测试。', 'The MCP address becomes usable when it opens to the public; it is in internal testing now.') + '</p></section>'
        '<section class="store-sec" id="auth"><h2>' + T('授权方式', 'Authorization') + '</h2><div class="store-two">'
        '<div><span>' + T('设备码（推荐）', 'Device code (recommended)') + '</span><p>' + T('AI 工具第一次调用时会给出一个 8 位码和链接。在浏览器登录 Sage，核对码、选账户，再给这把 Key 起名、选可用工作流、设预算。码 15 分钟内有效；只有账户所有者能确认。', 'On its first call the AI tool shows an 8-character code and a link. Sign in to Sage in your browser, check the code, choose an account, then name the key, choose its workflows and set budgets. The code is valid for 15 minutes; only the account owner can confirm.') + '</p></div>'
        '<div><span>' + T('手动创建 Key', 'Create a key manually') + '</span><p>' + T('AI 工具不支持设备码时，账户所有者在「个人设置 › API Key」新建一把 Key，复制后粘贴到工具里。完整 Key 只显示一次。', 'If the AI tool does not support device codes, the account owner creates a key in Personal settings › API keys and pastes it into the tool. The full key is shown only once.') + '</p>'
        '<a class="button secondary store-mt" href="' + F('account-keys') + '">' + T('获取 Key', 'Get a key') + '</a><small>' + T('需要登录', 'Sign-in required') + '</small></div></div>'
        '<p class="store-small store-mt">' + T('每把 Key 必填月度预算和单次上限，有效期 90 天、180 天或 1 年。调用请求头：', 'Every key needs a monthly budget and a per-run limit, and is valid for 90 days, 180 days or 1 year. Request header: ') + mono('Authorization: Bearer sk-sage-…') + '</p></section>'
        '<section class="store-sec" id="tools"><h2>' + T('工具说明', 'Tools') + '</h2><p>' + T('一个 MCP 地址提供 10 个通用工具，不为每条工作流单独开工具。调用前必须先报价，并把预计费用告诉用户。', 'One MCP address provides 10 general tools; there are no per-workflow tools. Always get a quote first and tell the user the estimated cost.') + '</p>'
        + '<div class="store-mt">' + table([T('工具', 'Tool'), T('作用', 'Purpose'), T('主要参数', 'Main inputs'), T('返回', 'Returns')], [[mono(a), b, c, d] for a, b, c, d in tools], 'is-tools') + '</div></section>'
        '<section class="store-sec" id="errors"><h2>' + T('错误码', 'Error codes') + '</h2><p>' + T('收到错误码时，按右列的说法告诉用户。', 'When an error code comes back, tell the user what the right column says.') + '</p>'
        + '<div class="store-mt">' + table([T('错误码', 'Code'), T('告诉用户', 'What to tell the user')], [[mono(a), b] for a, b in errs]) + '</div></section>'
        '<section class="store-sec" id="example" style="border:0"><h2>' + T('示例对话', 'Example conversation') + '</h2><p>' + T('报价时必须说清预计消耗、最多消耗和挂载的知识；超出单次上限时给出网页确认链接。', 'A quote must state the estimate, the maximum and the attached knowledge. Over the per-run limit, give the web confirmation link.') + '</p>'
        '<div class="store-chat store-mt">' + ''.join('<div class="' + ('is-agent' if w == agent else '') + '"><b>' + w + '</b><p>' + s + '</p></div>' for w, s in chat) + '</div></section>'
        '</article></div></main>')
    store_page('store-developers', T('开发者接入', 'For developers'), body, user=False)

# ---------------------------------------------------------------- MP05
DSTEPS = lambda: [T('核对码', 'Check code'), T('选账户', 'Choose account'), T('设置 Key', 'Set up key')]
def dsteps(cur):
    out = ''
    for i, s in enumerate(DSTEPS()):
        cls = 'is-done' if i < cur else ('is-cur' if i == cur else '')
        out += '<div class="' + cls + '"><i>' + ('✓' if i < cur else str(i + 1)) + '</i>' + s + '</div>'
    return '<div class="store-steps is-3">' + out + '</div>'
CODE = 'HKQT-7342'
def codecells(state=''):
    cells = ''.join('<span>' + c + '</span>' if c != '-' else '<em>–</em>' for c in CODE)
    return '<div class="store-code ' + state + '" aria-label="' + CODE + '">' + cells + '</div>'

def narrow(title_html, inner, foot):
    return ('<main id="main" class="page"><div class="store-narrow">' + title_html + '<div class="store-panel">' + inner + ('<div class="store-panel__foot">' + foot + '</div>' if foot else '') + '</div></div></main>')

def dtitle(sub):
    return ('<div class="store-narrow__head"><h1>' + T('授权 AI 工具使用 Sage Store', 'Authorize an AI tool to use Sage Store') + '</h1><p>' + sub + '</p></div>')

def device():
    # step 1
    inner = ('<div class="store-panel__body">' + dsteps(0) + '<p class="store-center">' + T('请核对：你的 AI 工具屏幕上显示的是', 'Check that your AI tool shows this code') + '</p>' + codecells() +
             '<dl class="store-quote store-mt"><dt>' + T('发起的工具', 'Tool') + '</dt><dd>Codex</dd><dt>' + T('码有效期', 'Code valid') + '</dt><dd>' + T('还剩 13 分钟（共 15 分钟）', '13 minutes left (15 in total)') + '</dd></dl>'
             '<p class="store-small store-mt">' + T('码不一致时不要继续，关闭此页即可。', 'If the codes differ, do not continue; just close this page.') + '</p></div>')
    foot = '<span class="grow"></span><a class="button secondary" href="#">' + T('取消', 'Cancel') + '</a><a class="button primary" href="' + F('store-device-account') + '">' + T('码一致，继续', 'Codes match, continue') + '</a>'
    store_page('store-device', T('设备码授权', 'Device authorization'), narrow(dtitle(T('链接已带上码，只需核对。', 'The link already filled in the code; just check it.')), inner, foot))
    # expired
    inner = ('<div class="store-panel__body">' + dsteps(0) + codecells('is-off') +
             '<div class="store-status is-bad store-mt" role="alert">' + icon('info-circle') + '<span>' + T('这个码已过期（15 分钟有效），请让 AI 工具重新发起授权。', 'This code expired (valid for 15 minutes). Ask the AI tool to start authorization again.') + '</span></div>'
             '<p class="store-small store-mt">' + T('码输错时提示“码不正确，请核对后重输”。', 'A mistyped code shows “The code is incorrect. Check it and enter it again.”') + '</p></div>')
    foot = '<span class="grow"></span><a class="button secondary" href="' + F('store') + '">' + T('回到 Sage Store', 'Back to Sage Store') + '</a>'
    store_page('store-device-expired', T('码已过期', 'Code expired'), narrow(dtitle(T('链接已带上码，只需核对。', 'The link already filled in the code; just check it.')), inner, foot))
    # step 2 and not-owner
    def accounts(sel_business):
        p = ('<span class="store-opt store-acct' + ('' if sel_business else ' is-on') + '"><i></i><span><b>' + T('李琳 · 个人', '李琳 · Personal') + '</b><small>' + T('所有者 · 余额 4,200 credits', 'Owner · balance 4,200 credits') + '</small></span></span>')
        b = ('<span class="store-opt store-acct' + (' is-on' if sel_business else '') + '"><i></i><span><b>' + T('众妙之门 · 企业', '众妙之门 · Business') + '</b><small>' + T('成员 · Key 从企业共享 credits 扣', 'Member · keys use shared business credits') + '</small></span></span>')
        return '<div class="store-opts is-col">' + p + b + '</div>'
    for name, biz in (('store-device-account', False), ('store-device-notowner', True)):
        warn = ('<div class="store-status is-warn store-mt" role="alert">' + icon('info-circle') + '<span>' + T('你在这个账户是成员。请让账户所有者确认这次授权。', 'You are a member of this account. Ask the account owner to confirm this authorization.') + '</span></div>') if biz else ''
        inner = ('<div class="store-panel__body">' + dsteps(1) + '<div class="store-field" style="margin-top:0"><span>' + T('把 Codex 接到哪个账户', 'Which account should Codex use') + '</span>' + accounts(biz) + '</div>' + warn +
                 '<p class="store-small store-mt">' + T('只有账户所有者能确认授权。这把 Key 的花费记到所选账户。', 'Only the account owner can confirm. This key’s spending is charged to the chosen account.') + '</p></div>')
        nxt = ('<span class="button primary is-disabled" aria-disabled="true">' + T('继续', 'Continue') + '</span>') if biz else ('<a class="button primary" href="' + F('store-device-key') + '">' + T('继续', 'Continue') + '</a>')
        foot = '<span class="grow"></span><a class="button secondary" href="' + F('store-device') + '">' + T('上一步', 'Back') + '</a>' + nxt
        store_page(name, T('选账户', 'Choose account'), narrow(dtitle(T('码已核对：', 'Code checked: ') + CODE + ' · Codex'), inner, foot))
    # step 3
    keys = [('Claude', KEY_CLAUDE, T('12月2日 10:42', 'Dec 2, 10:42')), ('Cursor', 'sk-sage-ac01-7c4d…21e8', T('12月1日 18:05', 'Dec 1, 18:05')), (T('扣子', 'Coze'), 'sk-sage-ac01-e9f0…4b7a', T('11月28日 09:12', 'Nov 28, 09:12'))]
    exist = ('<div class="store-exist"><div class="store-exist__head"><b>' + T('这个账户已有 5 把 Key', 'This account has 5 keys') + '</b><small>' + T('上限 20 把', 'Limit 20') + '</small></div>' +
             ''.join('<div><span>' + n + '</span>' + mono(k) + '<small>' + T('最后使用 ', 'Last used ') + t + '</small></div>' for n, k, t in keys) +
             '<a class="store-fold" href="' + F('account-keys') + '">' + T('查看全部 5 把', 'View all 5') + '</a></div>')
    wf = ''.join('<span class="store-opt sq' + (' is-on' if i == 0 else ' is-off') + '"' + ('' if i == 0 else ' aria-disabled="true"') + '><i></i>' + n + ('' if i == 0 else ' ' + chip(T('筹备中', 'In preparation'))) + '</span>'
                 for i, n in enumerate([WFN(), T('商品分镜', 'Product storyboard'), T('外部数据采集', 'External data collection')]))
    inner = ('<div class="store-panel__body">' + dsteps(2) + exist +
             '<div class="store-field"><span>' + T('这次授权', 'This authorization') + '</span><div class="store-opts is-col"><span class="store-opt is-on"><i></i>' + T('为 Codex 新建一把 Key', 'Create a new key for Codex') + '</span><span class="store-opt"><i></i>' + T('替换其中一把（同一个工具重装时用；旧 Key 24 小时后失效）', 'Replace one of them (for a reinstalled tool; the old key stops working after 24 hours)') + '</span></div></div>'
             '<div class="store-field"><label for="k-name">' + T('Key 名称', 'Key name') + ' <small>' + T('（必填）', '(required)') + '</small></label><input class="store-input" id="k-name" value="Codex"></div>'
             '<div class="store-field" role="group" aria-labelledby="k-wf"><span id="k-wf">' + T('可用工作流', 'Workflows') + '</span><div class="store-opts">' + wf + '</div></div>'
             '<div class="store-field"><span>' + T('可读企业知识库', 'Company knowledge bases') + '</span><div class="store-opts"><span class="store-opt is-off" aria-disabled="true"><i></i>' + T('选择企业知识库', 'Choose knowledge bases') + ' ' + chip(T('即将支持', 'Coming soon')) + '</span></div></div>'
             '<div class="store-grid2"><div class="store-field"><label for="k-month">' + T('月度预算', 'Monthly budget') + ' <small>' + T('（必填）', '(required)') + '</small></label><span class="store-unit"><input class="store-input" id="k-month" value="500"><i>credits</i></span><small class="store-hint">' + T('账户本月总预算还剩 1,110 credits', 'The account has 1,110 credits left in this month’s total budget') + '</small></div>'
             '<div class="store-field"><label for="k-run">' + T('单次上限', 'Per-run limit') + ' <small>' + T('（必填）', '(required)') + '</small></label><span class="store-unit"><input class="store-input" id="k-run" value="100"><i>credits</i></span><small class="store-hint">' + T('超出时需要你在网页确认', 'Above this you confirm on the web') + '</small></div></div>'
             '<div class="store-field"><span>' + T('有效期', 'Valid for') + '</span><div class="store-opts"><span class="store-opt is-on"><i></i>' + T('90 天', '90 days') + '</span><span class="store-opt"><i></i>' + T('180 天', '180 days') + '</span><span class="store-opt"><i></i>' + T('1 年', '1 year') + '</span></div></div></div>')
    foot = '<span class="grow">' + T('本次授权：新建 Key「Codex」· 李琳 · 个人', 'This authorization: new key “Codex” · 李琳 · Personal') + '</span><a class="button secondary" href="' + F('store-device-account') + '">' + T('上一步', 'Back') + '</a><a class="button primary" href="' + F('store-device-done') + '">' + T('确认授权', 'Authorize') + '</a>'
    store_page('store-device-key', T('设置 Key', 'Set up key'), narrow(dtitle(T('码已核对：', 'Code checked: ') + CODE + ' · Codex'), inner, foot))
    # done
    inner = ('<div class="store-panel__body"><div class="store-done">' + icon('check2', 22) + '<h2>' + T('已授权，回到 Codex 继续', 'Authorized. Go back to Codex to continue') + '</h2><p>' + T('Codex 已拿到自己的 Key，可以关闭此页。', 'Codex has its own key now. You can close this page.') + '</p></div>'
             '<dl class="store-quote"><dt>' + T('Key 名称', 'Key name') + '</dt><dd>Codex · ' + mono('sk-sage-ac01-5d2e…a71c') + '</dd><dt>' + T('账户', 'Account') + '</dt><dd>' + T('李琳 · 个人', '李琳 · Personal') + '</dd><dt>' + T('可用工作流', 'Workflows') + '</dt><dd>' + WFN() + '</dd>'
             '<dt>' + T('预算', 'Budgets') + '</dt><dd>' + T('每月 500 credits · 单次最多 100 credits', '500 credits a month · up to 100 credits a run') + '</dd><dt>' + T('有效期至', 'Valid until') + '</dt><dd>' + T('2027年3月2日', 'Mar 2, 2027') + '</dd></dl></div>')
    foot = '<span class="grow">' + T('范围和预算可以随时在 API Key 里改', 'Change scope and budgets any time in API keys') + '</span><a class="button secondary" href="' + F('account-keys') + '">' + T('管理 API Key', 'Manage API keys') + '</a>'
    store_page('store-device-done', T('已授权', 'Authorized'), narrow(dtitle(T('码已核对：', 'Code checked: ') + CODE + ' · Codex'), inner, foot))

# ---------------------------------------------------------------- MP10
def confirm():
    def rows(off=False):
        return ('<dl class="store-quote' + (' is-off' if off else '') + '"><dt>' + T('发起方', 'Source') + '</dt><dd>' + T('外部 · Claude · ', 'External · Claude · ') + mono(KEY_CLAUDE) + '</dd>'
                '<dt>' + T('工作流', 'Workflow') + '</dt><dd>' + WFN() + '</dd><dt>' + T('输入', 'Inputs') + '</dt><dd>' + T('15 张图 · 品类：吸奶器', '15 images · category: breast pumps') + '</dd>'
                '<dt>' + T('依据的知识', 'Knowledge') + '</dt><dd>' + T('平台通用规范<small>未挂载企业知识</small>', 'Platform general standard<small>No company knowledge attached</small>') + '</dd>'
                '<dt>' + T('费用', 'Cost') + '</dt><dd>' + T('预计消耗 150 credits，最多 150 credits（占位价）', 'Estimated 150 credits, at most 150 credits (placeholder price)') + '<small>' + T('这把 Key 单次上限 100 credits；本月已用 320 / 500 credits', 'This key’s per-run limit is 100 credits; 320 / 500 credits used this month') + '</small></dd>'
                '<dt>credits</dt><dd>' + T('余额 4,200 credits · 交付合格才扣，交付后 3 天内可申诉', 'Balance 4,200 credits · charged only for qualified results; appeal within 3 days of delivery') + '<small><a class="store-balance-link" href="' + F('billing') + '#credits">' + T('查看余额与充值', 'View balance and top-ups') + '<img src="icons/chevron-right.svg" alt=""></a></small></dd></dl>')
    head = '<div class="store-narrow__head"><h1>' + T('确认一笔超出单次上限的费用', 'Confirm a charge over the per-run limit') + '</h1><p>' + T('报价编号 Q8K2M4 · 由你的 AI 工具发起', 'Quote Q8K2M4 · started by your AI tool') + '</p></div>'
    inner = ('<div class="store-panel__body">' + rows() + '<div class="store-status store-mt">' + icon('info-circle') + '<span>' + T('报价还剩 27 分 40 秒。确认后 Claude 会开始运行；拒绝后这笔报价作废。', 'The quote is valid for 27 min 40 s. After you confirm, Claude starts the run; if you decline, the quote is void.') + '</span></div></div>')
    foot = '<span class="grow">' + T('本次确认：最多 150 credits · 15 张图 · Claude', 'This confirmation: up to 150 credits · 15 images · Claude') + '</span><a class="button secondary" href="#">' + T('拒绝', 'Decline') + '</a><a class="button primary" href="' + F('account-runs') + '">' + T('确认并运行', 'Confirm and run') + '</a>'
    store_page('store-confirm', T('超限确认', 'Confirm charge'), narrow(head, inner, foot))
    inner = ('<div class="store-panel__body"><div class="store-status is-bad" role="alert" style="margin-top:0">' + icon('info-circle') + '<span>' + T('报价已过期，请回到 AI 工具重新发起。', 'The quote expired. Go back to your AI tool and start again.') + '</span></div><div class="store-mt">' + rows(True) + '</div>'
             '<p class="store-small store-mt">' + T('已经确认或拒绝过的报价显示“这笔报价已处理”。', 'A quote that was already confirmed or declined shows “This quote has been handled.”') + '</p></div>')
    foot = '<span class="grow"></span><a class="button secondary" href="' + F('account-runs') + '">' + T('查看运行记录', 'View runs') + '</a>'
    store_page('store-confirm-expired', T('报价已过期', 'Quote expired'), narrow(head, inner, foot))

# ---------------------------------------------------------------- account area frame
BELL = '<a class="sage-notification-bell" href="notifications.html" aria-label="{}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M9 21h6"></path></svg></a>'
def acct_nav(fn):
    en = LANG == 'en'
    links = [('../index' + ('-en' if en else '') + '.html#product', T('产品', 'Product')), (F('team'), T('AI 团队', 'AI team')), (F('enterprise'), T('企业服务', 'Enterprise')), (F('pricing'), T('价格', 'Pricing')), (F('docs'), T('文档', 'Docs'))]
    other = fn.replace('-en.html', '.html') if en else fn.replace('.html', '-en.html')
    return ('<a class="skip-link" href="#main">' + T('跳至内容', 'Skip to content') + '</a><header class="r-nav"><a class="r-brand" href="../index' + ('-en' if en else '') + '.html"><img class="sage-logo" src="../assets/brand/sage-logo-product.svg" width="112" height="49" alt="Sage"></a>'
            '<button id="r-menu-toggle" type="button" aria-expanded="false" aria-controls="r-menu" aria-label="' + T('打开导航菜单', 'Open navigation menu') + '">' + T('菜单', 'Menu') + '</button><nav id="r-menu" class="r-links" aria-label="' + T('主导航', 'Main navigation') + '">' + ''.join('<a href="' + h + '">' + l + '</a>' for h, l in links) + '</nav>'
            '<div class="r-tools"><a href="' + other + '" lang="' + ('zh-CN' if en else 'en') + '">' + ('中文' if en else 'English') + '</a>' + BELL.format(T('通知', 'Notifications')) +
            '<details class="sage-account-menu"><summary>李琳</summary><div class="sage-account-panel"><a href="' + F('profile') + '">' + T('个人设置', 'Personal settings') + '</a><button type="button">' + T('退出登录', 'Sign out') + '</button></div></details>'
            '<a class="r-button small" href="' + F('download') + '" data-app-soon>' + T('下载', 'Download') + '</a></div></header>')

def aside(cur, context, biz=False, member=False):
    items = [('information', 'person', T('个人信息', 'Personal information'), F('profile')), ('usage', 'file-earmark-text', T('用量明细', 'Usage details'), F('account-usage')),
             ('billing', 'credit-card', T('我的账单', 'My bills'), F('billing')), ('organization', 'people', T('企业管理', 'Business management'), F('account-org')),
             ('security', 'shield-lock', T('安全设置', 'Security'), F('profile') + '#security'), ('keys', 'lock', T('API Key', 'API keys'), F('account-keys')),
             ('runs', 'list-check', T('运行记录', 'Runs'), F('account-runs')), ('review', 'clipboard-check', T('待验收与申诉', 'Acceptance & appeals'), F('account-review'))]
    if member:
        items = [i for i in items if i[0] not in ('billing', 'organization', 'keys')]
    # 与官网一致：账户切换放在左栏底部，有两个及以上账户时显示（示例人物有个人与众妙之门两个账户）。
    current = T('众妙之门 · 企业', '众妙之门 · Business') if biz else T('李琳 · 个人', '李琳 · Personal')
    ctx = ('<section class="account-switch" aria-label="' + T('计费账户', 'Billing account') + '"><label for="acct-select">' + T('当前计费账户', 'Current billing account') + '</label>'
           '<span class="sage-select sage-select--block"><button class="sage-select__toggle" id="acct-select" type="button" aria-haspopup="listbox" aria-expanded="false"><span class="sage-select__value">' + current + '</span>'
           '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></button></span></section>')
    out = ''
    for key, ic, label, href in items:
        badge = '<span class="acct-badge" aria-label="' + T('3 个待验收', '3 awaiting acceptance') + '">3</span>' if key == 'review' else ''
        out += '<a href="' + href + '"' + (' aria-current="page"' if key == cur else '') + '><img src="icons/' + ic + '.svg" width="20" height="20" alt=""><span>' + label + '</span>' + badge + '</a>'
    return '<aside aria-label="' + T('个人设置导航', 'Personal settings navigation') + '">' + out + ctx + '</aside>'

def acct_page(name, cur, title, content, context=False, extra='', biz=False, member=False):
    fn = F(name)
    en = LANG == 'en'
    alt = SEN['alternates'](fn) if en else SZH['alternates'](fn, False)
    html = ('<!doctype html><html lang="' + ('en' if en else 'zh-CN') + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>' + title + ' · Sage</title><meta name="robots" content="noindex,nofollow">' + alt +
            '<link rel="stylesheet" href="redesign.css"><link rel="stylesheet" href="experience.css"><link rel="stylesheet" href="content-pages.css"><link rel="stylesheet" href="store.css"><link rel="stylesheet" href="account.css">'
            '<script src="site-shell.js" defer></script><script src="store-shell.js" defer></script></head>'
            '<body class="sage-page page-profile acct">' + acct_nav(fn) +
            '<main id="main" class="sage-profile"><div class="sage-profile-layout">' + aside(cur, context, biz or member, member) + '<section class="sage-profile-card" aria-labelledby="profile-title">' + content + '</section></div></main>'
            + extra + SZH['LANG_FRAGMENT'].replace('${name}', name) + '</body></html>')
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(html)

def head(title, lead, actions=''):
    return ('<div class="acct-head"><div><h2 id="profile-title">' + title + '</h2>' + ('<p class="acct-lead">' + lead + '</p>' if lead else '') + '</div>' + ('<div class="acct-actions">' + actions + '</div>' if actions else '') + '</div>')
def btn(label, href='#', cls=''): return '<a class="cp-button ' + cls + '" href="' + href + '">' + label + '</a>'
def link(label, href='#'): return '<a class="acct-link" href="' + href + '">' + label + '</a>'

def dialog(did, title, sub, body, foot, closable=True):
    close = '<button type="button" class="store-dialog__close" aria-label="' + T('关闭', 'Close') + '">×</button>' if closable else ''
    return ('<dialog class="store-dialog acct-dialog" id="' + did + '" data-autoopen aria-labelledby="' + did + '-t">' + close + '<div class="store-panel__head"><div><h2 id="' + did + '-t" tabindex="-1">' + title + '</h2>' + ('<p>' + sub + '</p>' if sub else '') + '</div></div>'
            '<div class="store-panel__body">' + body + '</div><div class="store-panel__foot">' + foot + '</div></dialog>')

# ---------------------------------------------------------------- MP06 API keys
def keys_pages():
    def budget(used, pct, total='2,000', full=False):
        warn = ('<div class="store-status is-warn">' + icon('info-circle') + '<span>' + T('账户本月总预算已用完（' + used + ' / ' + total + ' credits），所有 Key 的报价都会被拦截，调高总预算后恢复。', 'This account has used its monthly total budget (' + used + ' / ' + total + ' credits). Quotes from every key are blocked until you raise it.') + ' ' + link(T('调整总预算', 'Adjust total budget')) + '</span></div>') if full else ''
        return ('<div class="acct-budget"><div class="acct-budget__row"><div><b>' + T('账户月度总预算', 'Monthly total budget for this account') + '</b><small>' + T('所有 Key 本月实际扣费合计；用完后所有 Key 的报价都会被拦截', 'All keys’ actual charges this month; when it runs out, every key’s quotes are blocked') + '</small></div>'
                '<div class="acct-budget__num"><b>' + used + '</b><span> / ' + total + ' credits</span>' + link(T('调整', 'Adjust')) + '</div></div><div class="acct-bar' + (' is-warn' if full else '') + '"><i style="width:' + pct + '"></i></div>' + warn + '</div>')
    actions = btn(T('复制一句提示词', 'Copy the one-line prompt'), '#', 'secondary') + btn(T('新建 Key', 'New key'), F('account-keys-new'))
    lead = T('每个 AI 工具一把 Key，最多 20 把。完整 Key 只在创建时显示一次。', 'One key per AI tool, up to 20. The full key is shown only once, when it is created.')
    K = [
        dict(n='Claude', k=KEY_CLAUDE, st=('', T('正常', 'Active')), used='320 / 500', pct='64%', last=T('12月2日 10:42', 'Dec 2, 10:42'), warn='', cur=True),
        dict(n='Cursor', k='sk-sage-ac01-7c4d…21e8', st=('', T('正常', 'Active')), used='410 / 500', pct='82%', last=T('12月1日 18:05', 'Dec 1, 18:05'), warn=T('本月预算已用 82%', '82% of the monthly budget used'), wcls='is-warn'),
        dict(n=T('扣子', 'Coze'), k='sk-sage-ac01-e9f0…4b7a', st=('is-unknown', T('7 天后到期', 'Expires in 7 days')), used='40 / 200', pct='20%', last=T('11月28日 09:12', 'Nov 28, 09:12'), warn=''),
        dict(n='ChatGPT', k='sk-sage-ac01-f81e…09aa', st=('', T('正常', 'Active')), used='0 / 300', pct='0%', last=T('还没有调用', 'Not used yet'), warn=''),
        dict(n=T('ChatGPT（旧）', 'ChatGPT (old)'), k='sk-sage-ac01-3a5b…c0d2', st=('is-prep', T('轮换中', 'Rotating')), used='120 / 300', pct='40%', last=T('12月2日 08:30', 'Dec 2, 08:30'), warn=T('轮换中，23 小时后失效', 'Rotating; stops working in 23 hours'), wcls='is-muted'),
    ]
    def keyrow(k):
        warn = ('<small class="acct-key__warn ' + k.get('wcls', '') + '">' + k['warn'] + '</small>') if k['warn'] else ''
        return ('<a class="acct-key" href="' + F('account-keys') + '"' + (' aria-current="true"' if k.get('cur') else '') + '><div class="acct-key__top"><b>' + k['n'] + '</b>' + chip(k['st'][1], k['st'][0] or 'is-ok') + '</div>' + mono(k['k']) +
                '<div class="acct-key__meta"><span>' + T('本月 ', 'This month ') + k['used'] + ' credits</span><span>' + k['last'] + '</span></div><div class="acct-bar is-thin' + (' is-warn' if k.get('wcls') == 'is-warn' else '') + '"><i style="width:' + k['pct'] + '"></i></div>' + warn + '</a>')
    audit = lambda first=None: table([T('时间', 'Time'), T('工具', 'Tool'), T('运行编号', 'Run'), T('来源 IP', 'Source IP'), 'credits'], ([first] if first else []) + [
        [T('12月2日 11:05', 'Dec 2, 11:05'), mono('sage_run'), 'R20261202-0045', '203.0.113.24', T('预留 150', 'Reserved 150')],
        [T('12月2日 11:04', 'Dec 2, 11:04'), mono('sage_quote'), '—', '203.0.113.24', '0'],
        [T('12月2日 10:42', 'Dec 2, 10:42'), mono('sage_get_run'), 'R20261130-0019', '203.0.113.24', '0'],
        [T('11月30日 16:20', 'Nov 30, 16:20'), mono('sage_run'), 'R20261130-0019', '198.51.100.7', '100'],
    ])
    wf = ''.join('<span class="store-opt sq' + (' is-on' if i == 0 else ' is-off') + '"' + ('' if i == 0 else ' aria-disabled="true"') + '><i></i>' + n + ('' if i == 0 else ' ' + chip(T('筹备中', 'In preparation'))) + '</span>'
                 for i, n in enumerate([WFN(), T('商品分镜', 'Product storyboard'), T('外部数据采集', 'External data collection'), T('广告诊断', 'Ad diagnosis')]))
    detail = lambda used_txt=T('320 credits（64%）· 另有 150 credits 预留中', '320 credits (64%) · 150 credits reserved'), pct='64%', bar_cls='', note='', first=None: ('<div class="acct-detail"><div class="acct-detail__head"><div><h3>Claude</h3>' + mono(KEY_CLAUDE) + '<small>' + T('12月1日由李琳授权 · 2027年3月1日到期', 'Authorized by 李琳 on Dec 1 · expires Mar 1, 2027') + '</small></div>'
              '<div class="acct-actions">' + btn(T('轮换', 'Rotate'), F('account-keys-rotate'), 'secondary') + btn(T('吊销', 'Revoke'), F('account-keys-revoke'), 'danger') + '</div></div>'
              '<section><div class="acct-sec-head"><h4>' + T('范围', 'Scope') + '</h4>' + link(T('编辑', 'Edit')) + '</div><dl class="acct-kv"><dt>' + T('可用工作流', 'Workflows') + '</dt><dd>' + WFN() + '</dd><dt>' + T('可读企业知识库', 'Company knowledge') + '</dt><dd>' + T('不读取 · 即将支持', 'None · coming soon') + '</dd></dl></section>'
              '<section><div class="acct-sec-head"><h4>' + T('预算', 'Budgets') + '</h4>' + link(T('编辑', 'Edit')) + '</div><dl class="acct-kv"><dt>' + T('月度预算', 'Monthly budget') + '</dt><dd>500 credits</dd><dt>' + T('单次上限', 'Per-run limit') + '</dt><dd>' + T('100 credits · 超出时<span class="store-nw">需要网页确认</span>', '100 credits · above this, confirm on the web') + '</dd>'
              '<dt>' + T('本月已用', 'Used this month') + '</dt><dd>' + used_txt + '<div class="acct-bar' + bar_cls + '"><i style="width:' + pct + '"></i></div></dd></dl>' + note +
              '<p class="store-small">' + T('保存修改时会写明变化，例如“本月预算从 500 改为 800 credits”。', 'Saving shows what changed, for example “Monthly budget from 500 to 800 credits”.') + '</p></section>'
              '<section><div class="acct-sec-head"><h4>' + T('调用记录', 'Call log') + '</h4>' + link(T('导出', 'Export')) + '</div>' + audit(first) + '</section></div>')
    main_html = lambda top, ks, det, acts=actions, foot=T('共 5 把 · 上限 20 把', '5 keys · limit 20'): head(T('API Key', 'API keys'), lead, acts) + top + '<div class="acct-keys"><div class="acct-keylist">' + ''.join(keyrow(k) for k in ks) + '<p class="acct-keylist__foot">' + foot + '</p></div>' + det + '</div>'
    main = main_html(budget('890', '45%'), K, detail())
    acct_page('account-keys', 'keys', T('API Key', 'API keys'), main)
    # 13.2: one key over its monthly budget, and the account over its monthly total budget (key budgets may add up to more)
    blocked = lambda why: [T('12月2日 11:20', 'Dec 2, 11:20'), mono('sage_quote'), '—', '203.0.113.24', why]
    kb = [dict(k) for k in K]
    kb[0].update(used='500 / 500', pct='100%', warn=T('本月预算已用完，报价已拦截', 'Monthly budget used up; quotes blocked'), wcls='is-warn')
    note = ('<div class="store-status is-warn">' + icon('info-circle') + '<span>' + T('这把 Key 本月预算已用完（500 / 500 credits），它的报价会被拦截，其他 Key 不受影响。', 'This key has used its monthly budget (500 / 500 credits). Its quotes are blocked; other keys are not affected.') + ' ' + link(T('调整预算', 'Adjust budget')) + '</span></div>')
    acct_page('account-keys-budget', 'keys', T('API Key', 'API keys'), main_html(budget('1,070', '54%'), kb, detail(T('500 credits（100%）', '500 credits (100%)'), '100%', ' is-warn', note, blocked(T('已拦截 · Key 预算用完', 'Blocked · key budget used up')))))
    kt = [dict(k) for k in K]
    for k, (u, p) in zip(kt, [('380 / 500', '76%'), ('410 / 500', '82%'), ('90 / 200', '45%'), ('0 / 300', '0%'), ('120 / 300', '40%')]):
        k.update(used=u, pct=p)
    acct_page('account-keys-total', 'keys', T('API Key', 'API keys'), main_html(budget('1,000', '100%', total='1,000', full=True), kt, detail(T('380 credits（76%）· 账户总预算已用完，报价已拦截', '380 credits (76%) · account total budget used up; quotes blocked'), '76%', first=blocked(T('已拦截 · 账户总预算用完', 'Blocked · total budget used up')))))
    # Business account: its keys spend only the shared business credits, never members' seat credits (PRD 13.2, risk 24)
    ks = [dict(k) for k in K]
    ks[0].update(warn=T('企业共享 credits 不足，报价已拦截', 'Not enough shared credits; quotes blocked'), wcls='is-warn')
    shared = ('<div class="store-status is-warn">' + icon('info-circle') + '<span>' + T('企业共享 credits 不足：Claude 这次报价需要 150 credits，企业共享余额 60 credits。企业账户的 Key 只扣企业共享 credits，成员的席位 credits 不给 Key 用；只买了席位、没有共享 credits 时，所有 Key 的报价都会被拦截。',
              'Not enough shared business credits: this Claude quote needs 150 credits and the shared balance is 60. Keys on a business account spend only shared business credits, never members’ seat credits; with seats only and no shared credits, every key’s quotes are blocked.') + ' ' + link(T('去充值', 'Top up'), F('billing') + '#credits') + '</span></div>')
    acct_page('account-keys-shared', 'keys', T('API Key', 'API keys'), main_html(budget('890', '45%')[:-len('</div>')] + shared + '</div>', ks, detail(first=blocked(T('已拦截 · 企业共享 credits 不足', 'Blocked · low shared credits')))), biz=True)
    # 20-key limit (PRD error KEY_LIMIT_REACHED): new key disabled until one is revoked
    acts_full = btn(T('复制一句提示词', 'Copy the one-line prompt'), '#', 'secondary') + '<span class="cp-button is-disabled" aria-disabled="true">' + T('新建 Key', 'New key') + '</span>'
    full_note = ('<div class="store-status is-warn" role="alert">' + icon('info-circle') + '<span>' + T('这个账户已有 20 把 Key，达到上限。请先吊销不用的 Key，再新建；AI 工具发起的设备码授权也会提示先吊销。', 'This account already has 20 keys, the limit. Revoke keys you no longer use before creating a new one; device-code requests from AI tools will also ask you to revoke one first.') + '</span></div>')
    acct_page('account-keys-full', 'keys', T('API Key', 'API keys'), main_html(budget('890', '45%')[:-len('</div>')] + full_note + '</div>', K, detail(), acts_full, T('共 20 把 · 已达上限，显示最近使用的 5 把', '20 keys · limit reached; showing the 5 used most recently') + ' ' + link(T('查看全部', 'View all'))))
    # empty
    empty = ('<div class="acct-empty">' + icon('lock', 28) + '<h3>' + T('还没有 Key', 'No keys yet') + '</h3><p>' + T('复制一句提示词让 AI 工具自动申请，或在这里手动创建。', 'Copy the one-line prompt and let your AI tool request one, or create one here.') + '</p><div class="acct-actions">' + btn(T('复制一句提示词', 'Copy the one-line prompt'), '#', 'secondary') + btn(T('新建 Key', 'New key'), F('account-keys-new')) + '</div></div>')
    acct_page('account-keys-empty', 'keys', T('API Key', 'API keys'), head(T('API Key', 'API keys'), lead) + budget('0', '0%') + empty)
    # dialogs on top of the list page
    newform = ('<div class="store-field" style="margin-top:0"><label for="n-name">' + T('名称', 'Name') + ' <small>' + T('（必填）', '(required)') + '</small></label><input class="store-input" id="n-name" placeholder="' + T('例如：同事的 Cursor', 'For example: a colleague’s Cursor') + '"></div>'
               '<div class="store-field" role="group" aria-labelledby="n-wf"><span id="n-wf">' + T('可用工作流', 'Workflows') + '</span><div class="store-opts">' + wf + '</div></div>'
               '<div class="store-grid2"><div class="store-field"><label for="n-month">' + T('月度预算', 'Monthly budget') + ' <small>' + T('（必填）', '(required)') + '</small></label><span class="store-unit"><input class="store-input" id="n-month" value="500"><i>credits</i></span></div>'
               '<div class="store-field"><label for="n-run">' + T('单次上限', 'Per-run limit') + ' <small>' + T('（必填）', '(required)') + '</small></label><span class="store-unit"><input class="store-input" id="n-run" value="100"><i>credits</i></span></div></div>'
               '<small class="store-hint">' + T('账户本月总预算还剩 1,110 credits', 'The account has 1,110 credits left in this month’s total budget') + '</small>'
               '<div class="store-field"><span>' + T('有效期', 'Valid for') + '</span><div class="store-opts"><span class="store-opt is-on"><i></i>' + T('90 天', '90 days') + '</span><span class="store-opt"><i></i>' + T('180 天', '180 days') + '</span><span class="store-opt"><i></i>' + T('1 年', '1 year') + '</span></div></div>')
    d = dialog('key-new', T('新建 Key', 'New key'), T('给不支持设备码的 AI 工具用。完整 Key 只显示一次。', 'For AI tools without device-code support. The full key is shown only once.'), newform,
               '<span class="grow"></span><a class="cp-button secondary" href="' + F('account-keys') + '">' + T('取消', 'Cancel') + '</a><a class="cp-button" href="' + F('account-keys-created') + '">' + T('生成 Key', 'Create key') + '</a>')
    acct_page('account-keys-new', 'keys', T('新建 Key', 'New key'), main, extra=d)
    full = 'sk-sage-ac01-EXAMPLE-0000-0000-0000'
    created = ('<div class="acct-secret">' + mono(full) + '<a class="cp-button secondary" href="#">' + icon('copy', 16) + T('复制', 'Copy') + '</a></div>'
               '<div class="store-status is-warn store-mt">' + icon('info-circle') + '<span>' + T('关闭后不能再查看完整 Key，只显示前缀和后 4 位。丢失后请轮换或新建。', 'After you close this, the full key cannot be shown again; only the prefix and last 4 characters remain. If you lose it, rotate it or create a new one.') + '</span></div>'
               '<label class="acct-check"><input type="checkbox"> ' + T('我已妥善保存', 'I have saved it somewhere safe') + '</label>')
    d = dialog('key-created', T('保存你的 Key', 'Save your key'), T('同事的 Cursor · 90 天后到期', 'A colleague’s Cursor · expires in 90 days'), created,
               '<span class="grow">' + T('勾选后才能关闭', 'Tick the box to close') + '</span><span class="cp-button is-disabled" aria-disabled="true">' + T('完成', 'Done') + '</span>', closable=False)
    acct_page('account-keys-created', 'keys', T('保存 Key', 'Save key'), main, extra=d)
    d = dialog('key-rotate', T('轮换 Key', 'Rotate key'), '', '<p>' + T('轮换后会生成一把新 Key，只显示一次。旧 Key「Claude · ', 'Rotating creates a new key, shown only once. The old key “Claude · ') + mono(KEY_CLAUDE) + T('」在 24 小时内继续可用，之后失效。', '” keeps working for 24 hours, then stops.') + '</p><p class="store-small store-mt">' + T('轮换期间列表会同时显示新旧两把，旧的带倒计时。范围和预算沿用。', 'During rotation the list shows both keys, the old one with a countdown. Scope and budgets carry over.') + '</p>',
               '<span class="grow">' + T('本次轮换：Claude · ', 'This rotation: Claude · ') + mono('…9f3c') + '</span><a class="cp-button secondary" href="' + F('account-keys') + '">' + T('取消', 'Cancel') + '</a><a class="cp-button" href="' + F('account-keys-created') + '">' + T('轮换', 'Rotate') + '</a>')
    acct_page('account-keys-rotate', 'keys', T('轮换 Key', 'Rotate key'), main, extra=d)
    d = dialog('key-revoke', T('吊销 Key', 'Revoke key'), '', '<p>' + T('吊销后这把 Key 立即失效。进行中的运行会继续完成，之后不能再报价或发起；其他 <span class="store-nw">Key 不受影响。</span>', 'The key stops working immediately. Runs in progress finish, but it cannot quote or start runs again. Other keys are not affected.') + '</p>',
               '<span class="grow">' + T('本次吊销：Claude · ', 'This revocation: Claude · ') + mono(KEY_CLAUDE) + '</span><a class="cp-button secondary" href="' + F('account-keys') + '">' + T('取消', 'Cancel') + '</a><a class="cp-button danger" href="' + F('account-keys') + '">' + T('吊销', 'Revoke') + '</a>')
    acct_page('account-keys-revoke', 'keys', T('吊销 Key', 'Revoke key'), main, extra=d)

# ---------------------------------------------------------------- MP07 runs
EXT = lambda n, k: T('外部 · ', 'External · ') + n + '<small>' + mono(k) + '</small>'
def runs_pages():
    filters = ('<div class="acct-filters">' + ''.join('<select aria-label="' + a + '"><option>' + b + '</option></select>' for a, b in [
        (T('来源', 'Source'), T('全部来源', 'All sources')), (T('工作流', 'Workflow'), T('全部工作流', 'All workflows')), (T('状态', 'Status'), T('全部状态', 'All statuses')), (T('时间', 'Time'), T('最近 30 天', 'Last 30 days'))]) + '</div>')
    st = lambda t, c='': chip(t, c)
    rows = [
        ['R20261202-0045', WFN(), EXT('Claude', KEY_CLAUDE), st(T('运行中', 'Running'), 'is-ok'), T('预留 150 credits', '150 credits reserved'), T('12月2日 11:05', 'Dec 2, 11:05'), '—'],
        ['R20261202-0042', WFN(), T('网页', 'Web'), st(T('已交付', 'Delivered'), 'is-ok'), T('0 credit · 首次免费试用', '0 credit · free first trial'), T('12月2日 10:37', 'Dec 2, 10:37'), T('12月5日 10:42', 'Dec 5, 10:42')],
        ['R20261201-0031', WFN(), EXT('Cursor', 'sk-sage-ac01-7c4d…21e8'), st(T('已交付', 'Delivered'), 'is-ok'), '120 credits', T('12月1日 18:00', 'Dec 1, 18:00'), T('12月4日 18:05', 'Dec 4, 18:05')],
        ['R20261130-0021', WFN(), EXT(T('扣子', 'Coze'), 'sk-sage-ac01-e9f0…4b7a'), st(T('已交付', 'Delivered'), 'is-ok'), '40 credits', T('11月30日 09:25', 'Nov 30, 09:25'), '<span class="acct-soon">' + T('12月3日 09:30', 'Dec 3, 09:30') + '</span>'],
        ['R20261130-0019', WFN(), EXT('Claude', KEY_CLAUDE), st(T('申诉中', 'In appeal'), 'is-unknown'), '100 credits', T('11月30日 16:20', 'Nov 30, 16:20'), T('11月30日 16:24 提交申诉', 'Appealed Nov 30, 16:24')],
        ['R20261128-0007', WFN(), T('网页', 'Web'), st(T('已取消 · 交付 2 张', 'Cancelled · 2 delivered'), 'is-prep'), '20 credits', T('11月28日 14:02', 'Nov 28, 14:02'), T('到期已验收', 'Accepted at deadline')],
        ['R20261127-0003', WFN(), EXT('ChatGPT', 'sk-sage-ac01-3a5b…c0d2'), st(T('失败', 'Failed'), 'is-bad'), T('0 credit · 预留已退回', '0 credit · reservation returned'), T('11月27日 10:11', 'Nov 27, 10:11'), '—'],
    ]
    for r in rows:
        r[0] = '<a class="acct-link" href="' + F('store-run-delivered') + '">' + r[0] + '</a>'
    cols = [T('运行编号', 'Run'), T('工作流', 'Workflow'), T('来源', 'Source'), T('状态', 'Status'), T('费用', 'Cost'), T('开始时间', 'Started'), T('验收截止', 'Acceptance deadline')]
    lead = T('网页、App 和 AI 工具发起的运行都在这里。点运行编号看交付物和依据的知识版本。', 'Runs started on the web, in the App and by AI tools. Open a run ID to see deliverables and knowledge versions.')
    acct_page('account-runs', 'runs', T('运行记录', 'Runs'), head(T('运行记录', 'Runs'), lead) + filters + table(cols, rows, 'acct-wide') + '<div class="profile-business-toolbar">' + btn(T('刷新', 'Refresh'), '#', 'secondary') + '<span class="store-small">' + T('共 13 条，显示最近 7 条', '13 runs; showing the latest 7') + '</span></div>')
    empty = ('<div class="acct-empty">' + icon('list-check', 28) + '<h3>' + T('还没有运行记录', 'No runs yet') + '</h3><p>' + T('去 Sage Store 试一单，或在 AI 工具里调用。', 'Try a run in Sage Store, or call it from your AI tool.') + '</p><div class="acct-actions">' + btn(T('复制一句提示词', 'Copy the one-line prompt'), '#', 'secondary') + btn(T('去 Sage Store', 'Go to Sage Store'), F('store')) + '</div></div>')
    mrows = [['<a class="acct-link" href="' + F('store-run-delivered') + '">R20261202-0051</a>', WFN(), T('网页', 'Web'), st(T('已交付', 'Delivered'), 'is-ok'), '50 credits', T('12月2日 14:10', 'Dec 2, 14:10'), T('12月5日 14:15', 'Dec 5, 14:15')],
             ['<a class="acct-link" href="' + F('store-run-delivered') + '">R20261201-0038</a>', WFN(), 'App', st(T('已交付', 'Delivered'), 'is-ok'), '80 credits', T('12月1日 09:30', 'Dec 1, 09:30'), T('已验收', 'Accepted')]]
    mlead = T('你在众妙之门是成员，这里只显示你本人发起的运行。账单、企业管理和 API Key 由企业管理员查看。', 'You are a member of 众妙之门, so only runs you started are shown. Bills, business management and API keys are handled by business admins.')
    acct_page('account-runs-member', 'runs', T('运行记录', 'Runs'), head(T('运行记录', 'Runs'), mlead) + filters + table(cols, mrows, 'acct-wide') + '<div class="profile-business-toolbar">' + btn(T('刷新', 'Refresh'), '#', 'secondary') + '<span class="store-small">' + T('共 2 条', '2 runs') + '</span></div>', member=True)
    acct_page('account-runs-empty', 'runs', T('运行记录', 'Runs'), head(T('运行记录', 'Runs'), lead) + empty)

# ---------------------------------------------------------------- MP08 acceptance & appeals
def review_pages():
    def tabs2(cur):
        return ('<div class="usage-tabs" role="tablist">' + ''.join('<a class="usage-tab" role="tab" href="' + F(k) + '" aria-selected="' + ('true' if k == cur else 'false') + '">' + v + '</a>' for k, v in [('account-review', T('待验收 3', 'Awaiting acceptance 3')), ('account-appeals', T('申诉', 'Appeals'))]) + '</div>')
    acts = lambda: '<div class="acct-row-actions">' + link(T('查看交付物', 'View'), F('store-run-delivered')) + link(T('确认验收', 'Accept')) + link(T('申诉', 'Appeal'), F('store-run-appeal')) + '</div>'
    rows = [
        ['R20261130-0021', WFN() + '<small>' + T('外部 · 扣子', 'External · Coze') + '</small>', T('4 张图 · 40 credits', '4 images · 40 credits'), '<span class="acct-soon">' + T('12月3日 09:30 · 还剩 22 小时', 'Dec 3, 09:30 · 22 hours left') + '</span>', acts()],
        ['R20261201-0031', WFN() + '<small>' + T('外部 · Cursor', 'External · Cursor') + '</small>', T('12 张图 · 120 credits', '12 images · 120 credits'), T('12月4日 18:05 · 还剩 2 天', 'Dec 4, 18:05 · 2 days left'), acts()],
        ['R20261202-0042', WFN() + '<small>' + T('网页', 'Web') + '</small>', T('4 张图 · 0 credit（首次免费试用）', '4 images · 0 credit (free first trial)'), T('12月5日 10:42 · 还剩 3 天', 'Dec 5, 10:42 · 3 days left'), acts()],
    ]
    cols = [T('运行编号', 'Run'), T('工作流', 'Workflow'), T('交付', 'Delivered'), T('验收截止', 'Acceptance deadline'), T('操作', 'Actions')]
    lead = T('交付后 3 天内可以申诉；确认验收后申诉期提前结束。到期没处理按已验收。', 'You can appeal within 3 days of delivery; accepting ends the window early. Runs not handled by the deadline count as accepted.')
    acct_page('account-review', 'review', T('待验收与申诉', 'Acceptance & appeals'), head(T('待验收与申诉', 'Acceptance & appeals'), lead) + tabs2('account-review') + table(cols, rows, 'acct-wide') + '<p class="store-small store-mt">' + T('按截止时间排序，不足 24 小时的标橙。', 'Sorted by deadline; under 24 hours left is shown in orange.') + '</p>')
    arow = [
        ['A1130-02', 'R20261130-0019' + '<small>' + T('外部 · Claude', 'External · Claude') + '</small>', T('场景-03.jpg · 第 3 条 · 结论判错', 'scene-03.jpg · item 3 · Wrong result'), T('11月30日 16:24', 'Nov 30, 16:24'), chip(T('申诉中 · 2 个工作日内判定', 'In review · decision within 2 business days'), 'is-unknown'), link(T('补充材料', 'Add material'))],
        ['A1124-01', 'R20261124-0012' + '<small>' + T('网页', 'Web') + '</small>', T('主图-02.jpg · 漏掉问题', 'main-02.jpg · missed an issue'), T('11月24日 11:02', 'Nov 24, 11:02'), chip(T('申诉成立 · 已退回 10 credits', 'Upheld · 10 credits returned'), 'is-ok'), link(T('查看理由', 'View reason'))],
        ['A1120-03', 'R20261120-0005' + '<small>' + T('外部 · Cursor', 'External · Cursor') + '</small>', T('细节-05.jpg · 依据引用错误', 'detail-05.jpg · wrong source cited'), T('11月20日 15:40', 'Nov 20, 15:40'), chip(T('不成立 · 未退 credits', 'Not upheld · no refund'), 'is-prep'), link(T('查看理由', 'View reason'))],
    ]
    acols = [T('申诉编号', 'Appeal'), T('运行', 'Run'), T('申诉内容', 'Appeal'), T('提交时间', 'Submitted'), T('进度与结果', 'Status and result'), T('操作', 'Actions')]
    acct_page('account-appeals', 'review', T('待验收与申诉', 'Acceptance & appeals'), head(T('待验收与申诉', 'Acceptance & appeals'), lead) + tabs2('account-appeals') + table(acols, arow, 'acct-wide') +
              '<p class="store-small store-mt">' + T('同一次运行只能申诉一次，之后可以补充材料。申诉成立退回的 credits 12 个月有效。', 'Each run can be appealed once; you can add material later. Credits returned for an upheld appeal are valid for 12 months.') + '</p>')

# ---------------------------------------------------------------- MP09 inside usage details
def usage_pages():
    def tabs3(cur):
        return ('<div class="usage-tabs" role="tablist">' + ''.join('<a class="usage-tab" role="tab" href="' + F(k) + '" aria-selected="' + ('true' if k == cur else 'false') + '">' + v + '</a>' for k, v in [('account-usage', T('全部明细', 'All records')), ('account-usage-workflow', T('按工作流', 'By workflow')), ('account-usage-key', T('按 Key', 'By key'))]) + '</div>')
    lead = '<p>' + T('仅展示你本人任务的时间、类型、状态<span class="store-nw">及实际点数。</span>', 'Only your task time, type, status and recorded Credits are shown.') + '</p>'
    note = '<p class="store-small acct-usage-note">' + T('预留中的 credits 交付后按合格单位结算，没用到的退回。余额、任务预占与充值见', 'Reserved credits settle by qualified units on delivery; the rest is returned. Balance, reserved credits and top-ups are in ') + '<a class="acct-link" href="' + F('billing') + '#credits">' + T('我的账单 › Sage Credits', 'My bills › Sage Credits') + '</a>' + T('。', '.') + '</p>'
    acc = T('李琳 · 个人', '李琳 · Personal')
    allrows = [
        [T('2026/12/2 11:05:12', '02/12/2026, 11:05:12'), acc, T('Sage Store · ', 'Sage Store · ') + WFN(), T('运行中', 'Running'), T('待结算', 'Unsettled')],
        [T('2026/12/2 10:42:00', '02/12/2026, 10:42:00'), acc, T('Sage Store · ', 'Sage Store · ') + WFN(), T('已完成', 'Completed'), '0'],
        [T('2026/12/2 09:18:40', '02/12/2026, 09:18:40'), acc, T('对话任务', 'Chat task'), T('已完成', 'Completed'), '12.5'],
        [T('2026/12/1 18:05:31', '01/12/2026, 18:05:31'), acc, T('Sage Store · ', 'Sage Store · ') + WFN(), T('已完成', 'Completed'), '120'],
    ]
    cols = [T('时间', 'Time'), T('账户', 'Account'), T('任务类型', 'Task type'), T('状态', 'Status'), 'Credits']
    toolbar = '<div class="profile-business-toolbar">' + btn(T('刷新', 'Refresh')) + '</div>'
    acct_page('account-usage', 'usage', T('用量明细', 'Usage details'), '<h2 id="profile-title">' + T('用量明细', 'Usage details') + '</h2>' + lead + tabs3('account-usage') + table(cols, allrows) + note + toolbar, context=False)
    wrows = [[WFN(), acc, '13', T('89 张图', '89 images'), '890', '150'], [T('合计', 'Total'), '', '13', T('89 张图', '89 images'), '890', '150']]
    wcols = [T('工作流', 'Workflow'), T('账户', 'Account'), T('运行次数', 'Runs'), T('计费单位', 'Billed units'), T('本月已扣 credits', 'Credits charged this month'), T('预留中 credits', 'Credits reserved')]
    acct_page('account-usage-workflow', 'usage', T('用量明细', 'Usage details'), '<h2 id="profile-title">' + T('用量明细', 'Usage details') + '</h2>' + lead + tabs3('account-usage-workflow') + table(wcols, wrows) + note + toolbar, context=False)
    krows = [['Claude<small>' + mono(KEY_CLAUDE) + '</small>', acc, '4', '320 / 500', '150'], ['Cursor<small>' + mono('sk-sage-ac01-7c4d…21e8') + '</small>', acc, '4', '410 / 500', '0'], ['ChatGPT<small>' + mono('sk-sage-ac01-f81e…09aa') + '</small>', acc, '0', '0 / 300', '0'],
             [T('ChatGPT（旧）', 'ChatGPT (old)') + '<small>' + mono('sk-sage-ac01-3a5b…c0d2') + '</small>', acc, '2', '120 / 300', '0'], [T('扣子', 'Coze') + '<small>' + mono('sk-sage-ac01-e9f0…4b7a') + '</small>', acc, '1', '40 / 200', '0'],
             [T('网页（不经 Key）', 'Web (no key)'), acc, '2', '0', '0']]
    kcols = [T('Key', 'Key'), T('账户', 'Account'), T('运行次数', 'Runs'), T('本月已扣 / 月度预算', 'Charged / monthly budget'), T('预留中 credits', 'Credits reserved')]
    acct_page('account-usage-key', 'usage', T('用量明细', 'Usage details'), '<h2 id="profile-title">' + T('用量明细', 'Usage details') + '</h2>' + lead + tabs3('account-usage-key') + table(kcols, krows) + note + toolbar, context=False)

# ---------------------------------------------------------------- Business management: per-member cap on shared credits (PRD 7.3-10, 14.3)
def org_pages():
    lead = T('共 4 位成员。Teams 每个付费名额的月内含 credits 只给本人用，企业加购的 credits 全员共享；Enterprise 只用企业共享 credits。成员先用本人席位 credits，用完再用企业共享 credits。管理员只能查看用量信息，不能查看他人的任务正文。',
             '4 members. On Teams, each paid seat’s monthly credits are for that member only, and credits the business buys are shared by everyone; Enterprise uses shared business credits only. Members spend their seat credits first, then shared credits. Admins see usage metadata, not other members’ task content.')
    pool = ('<div class="acct-budget"><div class="acct-budget__row"><div><b>' + T('企业共享 credits', 'Shared business credits') + '</b><small>' + T('本周期成员已用 1,120 credits；企业 API Key 的用量按 Key 预算管，不算进成员上限', 'Members used 1,120 credits this cycle; business API keys are governed by key budgets and do not count toward member limits') + '</small></div>'
            '<div class="acct-budget__num"><b>6,000</b><span> credits ' + T('余额', 'left') + '</span>' + link(T('查看余额与充值', 'Balance and top-ups'), F('billing') + '#credits') + '</div></div></div>')
    acts = lambda cap=False, role=True: ('<div class="acct-row-actions">' + link(T('查看用量', 'View usage')) + link(T('设共享上限', 'Set shared limit'), F('account-org-cap') if cap else '#') + (link(T('调整权限', 'Change permissions')) if role else '') + '</div>')
    member = lambda: T('成员（可使用）', 'Member (paid access)')
    rows = [
        [T('李琳（你）', '李琳 (you)') + '<small>li***@example.com</small>', T('管理员（可使用）', 'Admin (paid access)'), '320', T('不限', 'No limit'), acts(role=False)],
        ['wa***@example.com', member(), '500 ' + chip(T('已到上限', 'Limit reached'), 'is-unknown'), '500 credits', acts(cap=True)],
        ['ch***@example.com', member(), '300', T('不限', 'No limit'), acts()],
        ['zh***@example.com', member(), '0', T('0 · 不能用共享 credits', '0 · no shared credits'), acts()],
    ]
    cols = [T('成员', 'Member'), T('角色', 'Role'), T('本周期已用共享 credits', 'Shared credits used this cycle'), T('共享额度上限', 'Shared-credit limit'), T('操作', 'Actions')]
    rule = ('<p class="store-small store-mt">' + T('共享额度上限默认不限；设为 0 时，这位成员只能用本人席位 credits。上限只限制用量，不划拨 credits，也不影响本人席位 credits。周期与企业订阅的计费周期相同。',
            'Shared-credit limits default to no limit. At 0, the member can use only their seat credits. A limit caps usage only; it does not allocate credits or touch seat credits. The cycle matches the business subscription’s billing cycle.') + '</p>')
    invite = ('<section class="profile-section"><h3>' + T('邀请员工', 'Invite employees') + '</h3><p>' + T('已购买 5 个名额，已分配 4 个，邀请预留 0 个，可用 1 个。', 'Purchased: 5; assigned: 4; reserved for invitations: 0; available: 1.') + '</p>' + btn(T('新建邀请', 'Create invitation'), '#', 'secondary') + '</section>')
    main = head(T('企业管理', 'Business management'), '') + '<p class="acct-lead" style="margin:16px 0">' + lead + '</p>' + pool + table(cols, rows, 'acct-wide') + rule + invite
    acct_page('account-org', 'organization', T('企业管理', 'Business management'), main, biz=True)
    form = ('<div class="store-field" style="margin-top:0" role="group" aria-labelledby="cap-mode"><span id="cap-mode">' + T('企业共享 credits', 'Shared business credits') + '</span><div class="store-opts">'
            '<span class="store-opt"><i></i>' + T('不限（默认）', 'No limit (default)') + '</span><span class="store-opt is-on"><i></i>' + T('设上限', 'Set a limit') + '</span></div></div>'
            '<div class="store-field"><label for="cap-num">' + T('每个周期最多用', 'Most this member can use per cycle') + '</label><span class="store-unit"><input class="store-input" id="cap-num" value="800"><i>credits</i></span>'
            '<small class="store-hint">' + T('本周期已用 500 credits，企业共享余额 6,000 credits。填 0 即不能用企业共享 credits。', '500 credits used this cycle; 6,000 shared credits left. Enter 0 to block shared credits.') + '</small></div>'
            '<p class="store-small store-mt">' + T('保存后立即生效，下一次报价按新上限校验，已在运行的任务不受影响。上限只限制用量，不划拨 credits。', 'Changes apply at once: the next quote is checked against the new limit, and runs in progress are not affected. A limit caps usage only; it does not allocate credits.') + '</p>')
    d = dialog('org-cap', T('设置共享额度上限', 'Set shared-credit limit'), 'wa***@example.com · ' + member(), form,
               '<span class="grow">' + T('从 500 改为 800 credits', 'From 500 to 800 credits') + '</span><a class="cp-button secondary" href="' + F('account-org') + '">' + T('取消', 'Cancel') + '</a><a class="cp-button" href="' + F('account-org') + '">' + T('保存', 'Save') + '</a>')
    acct_page('account-org-cap', 'organization', T('设置共享额度上限', 'Set shared-credit limit'), main, extra=d, biz=True)
for LANG in ('zh', 'en'):
    developers(); device(); confirm(); keys_pages(); runs_pages(); review_pages(); usage_pages(); org_pages()
print('done')
