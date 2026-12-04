import { BRAND_ROW, svg } from './icons';
import { perUnit, type Workflow } from '../store/data';

/*
 * Static markup of the installed Sage App 0.1.16 shell (sidebar, 扩展管理, 市场), using its own class names
 * so v016.css (copied from the App) styles it exactly. Sample data only; nothing here talks to a backend.
 */

export type NavLabel = '新任务' | '搜索' | '进行中' | '收件' | '成果' | '专家' | '知识中心' | '扩展' | '自动化';
export type AccountState = 'closed' | 'open';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** Keep the last 4 chars on one line so a wrapped line never ends in 1–2 orphan CJK chars. Slices raw text, then escapes each part. */
const tail = (s: string, n = 4): string =>
  s.length <= n ? esc(s) : `${esc(s.slice(0, -n))}<span class="sg-tail">${esc(s.slice(-n)).replace(/ /g, '&nbsp;')}</span>`;

const NAV: { label: NavLabel; icon: string; group: 'top' | 'work' | 'resource' }[] = [
  { label: '搜索', icon: 'search', group: 'top' },
  { label: '进行中', icon: 'progress', group: 'work' },
  { label: '收件', icon: 'bell', group: 'work' },
  { label: '成果', icon: 'check', group: 'work' },
  { label: '专家', icon: 'expert', group: 'resource' },
  { label: '知识中心', icon: 'book', group: 'resource' },
  { label: '扩展', icon: 'puzzle', group: 'resource' },
  { label: '自动化', icon: 'clock', group: 'resource' },
];
const GROUPS = [
  { id: 'top', title: null },
  { id: 'work', title: '工作' },
  { id: 'resource', title: '资源' },
] as const;
// ?wf=all: the 进行中 demo with one workflow task per delivery state; sidebar counts and tree follow that list.
const WF_ALL = typeof window !== 'undefined' && new URLSearchParams(window.location.search).get('wf') === 'all';
const BADGES: Partial<Record<NavLabel, number>> = { 进行中: WF_ALL ? 5 : 2, 收件: 2 };

interface TreeGroup { label: string; items: { title: string; live?: boolean; unread?: boolean }[]; hidden: number }
const TREE: TreeGroup[] = [
  WF_ALL
    ? { label: '北美上新 Q1', items: [{ title: '储奶袋详情页审核', live: true }, { title: '暖奶器场景图审核', live: true }, { title: '婴儿背带主图审核', live: true }], hidden: 6 }
    : { label: '北美上新 Q1', items: [{ title: '吸奶器主图合规审核', live: true }, { title: 'TikTok 新品脚本' }, { title: '竞品评论分析' }], hidden: 3 },
  { label: '广告投放', items: [{ title: 'Meta 周报诊断', live: true }], hidden: 0 },
];

function navRow(label: NavLabel, icon: string, active: NavLabel | null): string {
  const cur = active === label;
  const kbd = label === '搜索' ? '<kbd class="sidebar-kbd">⌘K</kbd>' : '';
  const badge = BADGES[label] ? `<span class="sidebar-badge" aria-label="${BADGES[label]} 项">${BADGES[label]}</span>` : '';
  return `<div><button type="button" class="sidebar-row ${cur ? 'active' : ''}" aria-label="${label}" title="${label}"${cur ? ' aria-current="page"' : ''}>${svg(icon)}${label}${kbd}${badge}</button></div>`;
}

function tree(): string {
  let h = '<div class="sidebar-label sidebar-tree-section"><span>全部</span></div>';
  for (const g of TREE) {
    h += '<div class="sidebar-tree-group"><div class="sidebar-tree-workspace-row">';
    h += `<button type="button" class="sidebar-tree-workspace" aria-label="工作区 ${esc(g.label)}" title="${esc(g.label)}" aria-expanded="false"><span class="sidebar-tree-ws-glyph" aria-hidden="true">${svg('folder', 15)}</span><span>${esc(g.label)}</span></button>`;
    h += `<button type="button" class="icon-button sidebar-tree-workspace-menu-btn" aria-label="工作区 ${esc(g.label)} 操作" aria-haspopup="menu" aria-expanded="false">${svg('more', 14)}</button></div>`;
    for (const m of g.items) {
      h += `<button type="button" class="sidebar-tree-matter" title="${esc(m.title)}" aria-label="${esc(m.title)}"${m.unread ? ' data-unread="true"' : ''}><span class="sidebar-tree-dot ${m.live ? 'live' : ''}" aria-hidden="true"></span><span class="sidebar-tree-matter-title">${esc(m.title)}</span></button>`;
    }
    if (g.hidden > 0) h += `<button type="button" class="sidebar-tree-more" aria-expanded="false">展开显示 · 另 ${g.hidden} 个</button>`;
    h += '</div>';
  }
  return h;
}

/** Account menu. 用量 lives on the 账号与设置 page (PRD v1.3 6.2), not in this menu. */
function accountMenu(): string {
  return (
    '<div class="small-menu account-menu sg-account-menu" id="sage-account-menu" role="menu" aria-label="账号菜单">' +
    '<div class="sg-account-profile"><span class="avatar sg-account-avatar" aria-hidden="true">李</span><div><strong>Sage 桌面账号</strong><small class="account-menu-status"><span class="sg-nowrap">身份：已登录</span><br><span class="sg-nowrap">运行时：已连接</span></small></div></div>' +
    `<button type="button" class="sg-menu-item" data-danger="true" role="menuitem" aria-label="退出登录">${svg('logout')}退出登录</button>` +
    `<button type="button" class="sg-menu-item" role="menuitem" aria-label="外观" aria-haspopup="menu" aria-expanded="false">${svg('theme')}外观${svg('right', 14)}</button>` +
    `<button type="button" class="sg-menu-item" role="menuitem" aria-label="检查更新">${svg('refresh')}检查更新</button>` +
    `<button type="button" class="sg-menu-item" role="menuitem" aria-label="关于 Sage">${svg('info')}关于 Sage</button>` +
    `<button type="button" class="sg-menu-item" role="menuitem" aria-label="账号与设置页" data-href="/v016/settings">${svg('settings')}账号与设置</button>` +
    '</div>'
  );
}

export function sidebarHtml({ active, account = 'closed', settings = false }: { active: NavLabel | null; account?: AccountState; settings?: boolean }): string {
  const open = account === 'open';
  let h = '<aside class="product-sidebar  " aria-label="桌面侧栏">';
  h += `<div class="sidebar-top"><span class="window-dots v016-dots" aria-hidden="true"><i></i><i></i><i></i></span><button class="icon-button" aria-label="收起侧栏" title="收起侧栏" aria-expanded="true" aria-controls="desktop-sidebar-content">${svg('panel')}</button></div>`;
  h += '<nav id="desktop-sidebar-content" class="sidebar-content" aria-label="主导航">' + BRAND_ROW;
  h += '<div class="sidebar-primary">';
  h += `<button class="sidebar-row new-task ${active === '新任务' ? 'active' : ''}" aria-label="新任务" title="新任务"${active === '新任务' ? ' aria-current="page"' : ''}>${svg('compose')}新任务<kbd class="sidebar-kbd">⌘N</kbd></button>`;
  for (const g of GROUPS) {
    h += `<div class="sidebar-group" role="group"${g.title ? ` aria-label="${g.title}"` : ''}>`;
    if (g.title) h += `<div class="sidebar-group-label" aria-hidden="true">${g.title}</div>`;
    for (const n of NAV.filter((x) => x.group === g.id)) h += navRow(n.label, n.icon, active);
    h += '</div>';
  }
  h += '<div class="sidebar-divider"></div>';
  h += '<div class="sidebar-label"><button type="button" class="sidebar-label-link" aria-label="工作区" title="工作区">工作区</button><span class="sidebar-label-actions"><button type="button" class="sidebar-label-link" aria-label="全部任务">全部任务</button></span></div>';
  h += tree();
  h += '</div>';
  // 用量并入底部“账号与设置”行（LL 12-03）：副行直接显示本期用量，详情在「账号与设置」页。
  h += '<div class="sidebar-bottom"><div class="account-root">';
  h += `<button class="account-row" aria-label="账号与设置" title="账号与设置" aria-haspopup="menu" aria-expanded="${open}"${open ? ' aria-controls="sage-account-menu"' : ''}${settings ? ' aria-current="page"' : ''}><span class="avatar v016-avatar" aria-hidden="true">李</span><span><strong>账号与设置</strong><small>本期已用 1,180 credits</small></span>${svg('down', 14)}</button>`;
  if (open) h += accountMenu();
  h += '</div></div></nav></aside>';
  return h;
}

/* ---------- 扩展管理 › 工作流 ---------- */

export interface VendorWorkflow { id: string; name: string; vendor: string; cat: string; oneLiner: string; card: string; price: string; outputs: string; needs: string; added: boolean }

/** Sample vendor workflows (四期 · 开放服务商). Names are invented examples, not real vendors. */
export const VENDOR_WORKFLOWS: VendorWorkflow[] = [
  { id: 'listing-l10n', name: '多语言 Listing 本地化', vendor: '星桥跨境', cat: '电商运营', oneLiner: '把一条英文 Listing 改写成德、法、西、意、日语版本，按当地搜索习惯重写标题和五点描述，不是逐句翻译', card: '把英文 Listing 改写成德、法、西、意、日语版本', price: '20 credits / ASIN · 语言', outputs: '每种语言一份 Listing 文案，附关键词对照表', needs: '英文 Listing 或 ASIN、站点', added: true },
  { id: 'tiktok-creators', name: 'TikTok 达人建联', vendor: '海潮出海工作室', cat: '社媒与达人', oneLiner: '按品类、粉丝量和预算筛选 TikTok 达人，发出合作邀约并跟进回复，交付回复达人名单和沟通记录', card: '按品类、粉丝量和预算筛选 TikTok 达人并发出邀约', price: '15 credits / 位回复的达人', outputs: '达人名单（主页、粉丝量、报价）与沟通记录', needs: '商品资料、预算、目标国家', added: true },
  { id: 'aplus-design', name: '亚马逊 A+ 页面设计', vendor: '云帆电商设计', cat: '内容创作', oneLiner: '根据商品资料和卖点出一套 A+ 页面模块设计稿，含模块文案与切图', card: '根据商品资料和卖点出一套 A+ 页面模块设计稿', price: '400 credits / 套', outputs: 'A+ 设计稿（PSD 与切图）和模块文案', needs: '商品图、卖点、品牌视觉规范', added: false },
  { id: 'review-reply', name: '差评回复与申诉草稿', vendor: '北辰跨境客服', cat: '客服', oneLiner: '读取近 30 天差评，按平台规则写回复和移除申诉草稿，标出可申诉的评论', card: '读取近 30 天差评，写回复和移除申诉草稿', price: '3 credits / 条差评', outputs: '回复草稿、申诉草稿与可申诉评论清单', needs: '店铺差评导出表', added: false },
];

const STATUS_BADGE: Record<Workflow['status'], { text: string; kind: string }> = {
  trial: { text: '可试用', kind: 'tier' },
  listed: { text: '已上架', kind: 'trust' },
  preparing: { text: '筹备中', kind: 'origin' },
};

export function officialCard(w: Workflow, selected: boolean): string {
  const st = STATUS_BADGE[w.status];
  const meta = `${perUnit(w)}${w.trial && w.trial !== '—' ? ` · ${w.trial}` : ''}`;
  const second = w.status === 'preparing' ? '登记需求' : '使用工作流';
  return (
    `<article class="market-snapshot-card extension-card${selected ? ' v016-selected' : ''}" data-extension-id="${w.id}">` +
    `<header class="market-card-head"><strong title="${esc(w.name)}">${esc(w.name)}</strong><span class="market-card-badges"><span class="market-badge" data-badge="${st.kind}">${st.text}</span><span class="market-badge" data-badge="origin">官方</span></span></header>` +
    `<p class="extension-card-desc" title="${esc(w.oneLiner)}">${tail(w.card)}</p>` +
    `<span class="page-note extension-card-meta">${esc(meta)}</span>` +
    `<div class="market-card-actions"><button type="button" class="text-button" aria-label="查看 ${esc(w.name)} 详情">查看详情</button><button type="button" class="text-button" aria-label="${second} ${esc(w.name)}">${second}</button></div>` +
    '</article>'
  );
}

export function vendorCard(v: VendorWorkflow): string {
  return (
    `<article class="market-snapshot-card extension-card" data-extension-id="${v.id}">` +
    `<header class="market-card-head"><strong title="${esc(v.name)}">${esc(v.name)}</strong><span class="market-card-badges"><span class="market-badge" data-badge="origin">服务商</span></span></header>` +
    `<p class="extension-card-desc" title="${esc(v.oneLiner)}">${tail(v.card)}</p>` +
    `<span class="page-note extension-card-meta">${esc(v.vendor)} · ${esc(v.price)}</span>` +
    `<div class="market-card-actions"><button type="button" class="text-button" aria-label="查看 ${esc(v.name)} 详情">查看详情</button><button type="button" class="text-button" aria-label="使用工作流 ${esc(v.name)}">使用工作流</button></div>` +
    '</article>'
  );
}

function topline(bell: boolean): string {
  return bell ? `<div class="shell-topline"><button type="button" class="icon-button" aria-label="通知中心">${svg('bell')}</button></div>` : '<div class="shell-topline v016-topline-empty"></div>';
}

export type ExtKind = 'workflow' | 'plugin' | 'skill' | 'connector' | 'agent';
export type HeadMode = 'own' | 'market';
const KIND_TAB: Array<[ExtKind, string]> = [['workflow', '工作流'], ['plugin', '插件'], ['skill', '技能'], ['connector', '连接器'], ['agent', '智能体']];
/** Only 工作流 and 插件 have an external market (LL 12-03). */
export const MARKET_KINDS: ExtKind[] = ['workflow', 'plugin'];

const route = (mode: HeadMode, k: ExtKind) => `/v016/${mode === 'market' ? 'market' : 'extensions'}${k === 'workflow' ? '' : `?kind=${k}`}`;

/** Top-right button of 扩展管理 (LL 12-03): 市场 on 工作流 / 插件, 添加 on 技能, 添加MCP on 连接器, none on 智能体; 已安装 in the market view. 添加 / 添加MCP dialogs are not designed yet. */
function headButton(mode: HeadMode, kind: ExtKind): string {
  // 样式照第 3 页（LL 12-03）：市场 / 已安装 = 浅灰 ghost（market-back），添加类 = 实心 #396397（head-add）。
  const ghost = (label: string, href?: string) => `<button type="button" class="market-back" aria-label="${label}"${href ? ` data-href="${href}"` : ''}>${label}</button>`;
  const solid = (label: string) => `<button type="button" class="head-add" aria-label="${label}">${label}</button>`;
  if (mode === 'market') return ghost('已安装', route('own', kind));
  if (kind === 'plugin') return solid('添加') + ghost('市场', route('market', kind));
  if (MARKET_KINDS.includes(kind)) return ghost('市场', route('market', kind));
  if (kind === 'skill') return solid('添加');
  if (kind === 'connector') return solid('添加MCP');
  return '';
}

/** Page header and category bar of 扩展管理 (A01), shared by every category and by the market view (title stays 扩展管理; the market bar lists 工作流 / 插件 only). Tabs carry data-href so the React host can route. */
export function extensionsHeadHtml(kind: ExtKind, counts: Partial<Record<ExtKind, number | string>>, mode: HeadMode = 'own'): string {
  const label = KIND_TAB.find(([k]) => k === kind)![1];
  const tabs = mode === 'market' ? KIND_TAB.filter(([k]) => MARKET_KINDS.includes(k)) : KIND_TAB;
  const tab = ([k, l]: [ExtKind, string]) => {
    const c = counts[k];
    return `<button type="button" role="tab" aria-label="${l}" aria-selected="${k === kind}" class="${k === kind ? 'active' : ''}" data-href="${route(mode, k)}">${l}<span class="extensions-count">${c === undefined ? '-' : c}</span></button>`;
  };
  const btn = headButton(mode, kind);
  return (
    `<div class="extensions-header"><div><h1>扩展管理</h1></div>${btn ? `<div class="page-tools" aria-label="${mode === 'market' ? '市场工具' : '已安装工具'}">${btn}</div>` : ''}</div>` +
    '<div class="page-tools extensions-install-row"><div class="page-tabs" role="tablist" aria-label="扩展类型">' +
    tabs.map(tab).join('') +
    `</div><div class="extensions-install-tools"><button type="button" class="market-back" aria-label="刷新">刷新</button><input aria-label="搜索${label}" placeholder="搜索${label}" value=""></div></div>`
  );
}

export function toplineHtml(bell = true): string {
  return topline(bell);
}
/* ---------- 账号与设置（含用量与账单） ---------- */

/** 账号与设置 (Figma 统一设计稿 B4): account card plus 用量与账单. Placeholder figures; "去充值" goes to the Sage billing page; no low-balance warning. */
export function settingsHtml(): string {
  const row = (label: string, value: string) => `<div class="v016-set-row"><dt>${label}</dt><dd>${value}</dd></div>`;
  return (
    '<div class="home-page">' + topline(true) +
    '<section class="extensions-page v016-settings" aria-label="账号与设置">' +
    '<div class="extensions-header"><div><h1>账号与设置</h1><p class="v016-set-lead">账号信息、用量与账单；充值统一走 Sage 计费页</p></div></div>' +
    '<section class="v016-set-card" aria-labelledby="v016-set-account"><h2 id="v016-set-account">账号</h2>' +
    '<div class="v016-set-identity"><span class="avatar v016-avatar" aria-hidden="true">李</span><span><strong>Sage 桌面账号</strong><small>邮箱（占位）</small></span></div>' +
    '<dl>' + row('账户', 'Sage 账户（与 Sage Store 同一账号）') + row('计划', '占位') + '</dl></section>' +
    '<section class="v016-set-card" aria-labelledby="v016-set-usage"><h2 id="v016-set-usage">用量与账单</h2>' +
    '<div class="v016-set-balance"><span><strong>3,240</strong><small>可用余额（credits，占位价）</small></span><button type="button" class="v016-set-topup" aria-label="去充值（打开 Sage 计费页）">去充值</button></div>' +
    '<dl>' + row('本期已用', '1,180 credits') + row('预留中', '120 credits') +
    '<div class="v016-set-row"><dt>用量详情</dt><dd><button type="button" class="text-button v016-set-link" aria-label="查看用量详情">查看用量详情 →</button></dd></div></dl></section>' +
    '</section></div>'
  );
}
