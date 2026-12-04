// Static fixtures so the App renders without the Django backend (design capture only).
const now = new Date('2026-12-02T10:30:00+08:00').toISOString();
const session = {
  authenticated: true, csrf_token: 'x', active_account_id: 'acc-1',
  user: { id: 'u1', display_name: '李琳', masked_identifier: 'li***@lute.com', avatar_url: null },
  accounts: [{ id: 'acc-1', name: '路特品牌', kind: 'business', role: 'owner' }],
  capabilities: {},
};
const ws = { items: [
  { id: 'w1', name: '北美上新 Q1', pinned_at: now, task_count: 6, unread_count: 1, recent_tasks: [
    { id: 't1', title: '吸奶器主图合规审核', status: 'running', unread: true, last_activity_at: now },
    { id: 't2', title: 'TikTok 新品脚本', status: 'done', last_activity_at: now },
    { id: 't3', title: '竞品评论分析', status: 'done', last_activity_at: now } ] },
  { id: 'w2', name: '广告投放', pinned_at: null, task_count: 3, recent_tasks: [
    { id: 't4', title: 'Meta 周报诊断', status: 'done', last_activity_at: now } ] } ], total: 2, offset: 0 };
const EXT_MARKET = [
  { id: 'web-fetch', kind: 'plugin', name: '网页抓取', description: '抓取公开网页正文交给专家阅读，不进公共库', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: null, latest_version: 'v2.1', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 41000, connection: null, required_connector: null, missing_connection: false },
  { id: 'review-mining', kind: 'skill', name: '竞品评论分析', description: '归纳竞品差评与高频诉求，输出机会点清单', publisher_tier: 'community_reviewed', access: 'none', billing_note: null, installed_version: null, latest_version: 'v1.3', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 2400, connection: null, required_connector: null, missing_connection: false },
  { id: 'amazon-weekly', kind: 'skill', name: 'Amazon 经营周报', description: '按固定口径整理店铺一周经营数据，生成周报', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: null, latest_version: 'v1.0', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 5600, connection: null, required_connector: null, missing_connection: false },
  { id: 'github', kind: 'connector', name: 'GitHub', description: '读取仓库、Issue 与 PR，让专家基于代码上下文工作', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: null, latest_version: 'v1.4', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 32000, connection: { id: 'cn-gh', extension_id: 'github', state: 'not_connected', connected_at: null, last_error_code: null }, required_connector: null, missing_connection: false },
  { id: 'context7', kind: 'connector', name: 'Context7', description: '检索最新官方文档与示例，回答开发问题', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: null, latest_version: 'v1.1', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 18000, connection: { id: 'cn-c7', extension_id: 'context7', state: 'not_connected', connected_at: null, last_error_code: null }, required_connector: null, missing_connection: false },
];
// ?wf=all on the active list shows a workflow task in each delivery state (design capture only).
const wfRow = (id: string, title: string, status: string, settle: 'delivered' | 'appealed' | 'cancelled', delivered: number, activity: string) => ({ id, title, status, current_step: { id: 's3', order: 4, title: '交付与验收', activity, status: settle === 'appealed' ? 'queued' : status }, workspace: { id: 'w1', name: '北美上新 Q1' }, progress: { done: 3, total: 4 }, stuck_rounds: 0, experts: [{ id: 'e1', name: '林溪', avatar_ref: null }], source_automation: null, workflow: { name: '工业级内容审核', unit: '张', settle, delivered }, last_activity_at: now });
const WF_DEMO = [
  wfRow('t5', '储奶袋详情页审核', 'awaiting_user', 'delivered', 8, '等你验收 · 12月5日 10:42 前可申诉'),
  wfRow('t6', '暖奶器场景图审核', 'awaiting_user', 'cancelled', 2, '等你验收 2 张 · 没审的 3 张不计费'),
  wfRow('t7', '婴儿背带主图审核', 'running', 'appealed', 6, '运营 2 个工作日内判定'),
];
const wfAll = typeof location !== 'undefined' && new URLSearchParams(location.search).get('wf') === 'all';
const fixtures: Array<[RegExp, unknown]> = [
  [/^auth\/session/, session],
  [/^account\/profile/, { preferred_name: '李琳', display_name: '李琳', assistant_name: 'Sage 助手' }],
  [/^app\/extensions\?tab=installed/, { items: [], total: 0, offset: 0, tab: 'installed', counts: { installed: 12 }, kind_counts: { plugin: 4, skill: 6, connector: 2, agent: 0 } }],
  [/^app\/workspaces$/, ws],
  [/^app\/tasks\/active/, { counts: wfAll ? { all: 5, awaiting_user: 3, stuck: 0 } : { all: 2, awaiting_user: 1, stuck: 0 }, items: [
    ...(wfAll ? WF_DEMO : []),
    { id: 't1', title: '吸奶器主图合规审核', status: 'running', current_step: { id: 's2', order: 3, title: '逐张审核', activity: '审核第 3/5 张', status: 'running' }, workspace: { id: 'w1', name: '北美上新 Q1' }, progress: { done: 2, total: 4 }, stuck_rounds: 0, experts: [{ id: 'e1', name: '林溪', avatar_ref: null }], source_automation: null, workflow: { name: '工业级内容审核', unit: '张', settle: null, delivered: 0 }, last_activity_at: now },
    { id: 't4', title: 'Meta 周报诊断', status: 'awaiting_user', current_step: { id: 's1', order: 1, title: '确认周报口径', activity: '等你确认周报口径', status: 'awaiting_user' }, workspace: { id: 'w2', name: '广告投放' }, progress: { done: 0, total: 2 }, stuck_rounds: 0, experts: [{ id: 'e2', name: '周屿', avatar_ref: null }], source_automation: null, last_activity_at: now },
  ], total: wfAll ? 5 : 2 }],
  [/^app\/inbox\/decisions/, { badge_count: 2, counts: { all: 2, decisions: 2 }, items: [], total: 2 }],
  [/^app\/tasks(\?|$)/, { items: [{ id: 't9', title: '品牌 VLOG 选题' }], total: 1 }],
  [/^app\/extensions(\?|$)/, { items: EXT_MARKET, total: EXT_MARKET.length, offset: 0, tab: 'market', counts: { installed: 12 }, kind_counts: { plugin: 1, skill: 2, connector: 2, agent: 0 } }],
  [/^billing\/account/, { account: { id: 'acc-1', kind: 'business', name: '路特品牌' }, credits: { available: '4200' } }],
  [/^billing\/subscriptions/, { items: [] }],
  [/^app\/usage\/summary/, { period_total: '6000', period_used: '1800', daily_average: '60', period_end: '2026-12-31T23:59:59+08:00' }],
  [/^app\/usage\/tasks/, { items: [], total: 0 }],
];
const w = window as unknown as { __mockMiss: string[] };
w.__mockMiss = [];
const real = window.fetch.bind(window);
window.fetch = async (input: RequestInfo | URL, init?: RequestInit) => {
  const url = typeof input === 'string' ? input : input instanceof URL ? input.href : input.url;
  const u = new URL(url, location.origin);
  if (!u.pathname.startsWith('/api/')) return real(input, init);
  const path = u.pathname.slice(5) + (u.search || '');
  const hit = fixtures.find(([re]) => re.test(path));
  if (!hit) w.__mockMiss.push((init?.method || 'GET') + ' ' + path);
  return new Response(JSON.stringify(hit ? hit[1] : {}), { status: 200, headers: { 'Content-Type': 'application/json' } });
};
export {};
