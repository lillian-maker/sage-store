import type { TagTone } from '../../components/Tag/Tag';
import type { ExtensionItem } from '../extensions/api';

/** Installed-list fixtures for the scheme boards: badge states mirror Accio's status badges, worded with the App's own 连接 vocabulary. */
export const INSTALLED_EXT: ExtensionItem[] = [
  { id: 'web-fetch', kind: 'plugin', name: '网页抓取', description: '抓取公开网页正文交给专家阅读，不进公共库', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: 'v2.0', latest_version: 'v2.1', install_state: 'installed', enabled: true, used_by_expert_count: 3, used_by_inbox: false, global_usage_count: 41000, connection: null, required_connector: null, missing_connection: false },
  { id: 'review-mining', kind: 'skill', name: '竞品评论分析', description: '归纳竞品差评与高频诉求，输出机会点清单', publisher_tier: 'community_reviewed', access: 'none', billing_note: null, installed_version: 'v1.3', latest_version: 'v1.3', install_state: 'installed', enabled: true, used_by_expert_count: 2, used_by_inbox: false, global_usage_count: 2400, connection: null, required_connector: null, missing_connection: false },
  { id: 'amazon-weekly', kind: 'skill', name: 'Amazon 经营周报', description: '按固定口径整理店铺一周经营数据，生成周报', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: 'v1.0', latest_version: 'v1.0', install_state: 'installed', enabled: true, used_by_expert_count: 1, used_by_inbox: false, global_usage_count: 5600, connection: null, required_connector: null, missing_connection: false },
  { id: 'ppt', kind: 'plugin', name: '演示文稿', description: '把 PPTX 处理能力集成进来：创建、模板复用、缩略图生成', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: 'v1.1', latest_version: 'v1.1', install_state: 'disabled', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 12000, connection: null, required_connector: null, missing_connection: false },
  { id: 'github', kind: 'connector', name: 'GitHub', description: '读取仓库、Issue 与 PR，让专家基于代码上下文工作', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: 'v1.4', latest_version: 'v1.4', install_state: 'installed', enabled: true, used_by_expert_count: 2, used_by_inbox: false, global_usage_count: 32000, connection: { id: 'cn-gh', extension_id: 'github', state: 'not_connected', connected_at: null, last_error_code: null }, required_connector: null, missing_connection: false },
  { id: 'context7', kind: 'connector', name: 'Context7', description: '检索最新官方文档与示例，回答开发问题', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: 'v1.1', latest_version: 'v1.1', install_state: 'installed', enabled: true, used_by_expert_count: 1, used_by_inbox: false, global_usage_count: 18000, connection: { id: 'cn-c7', extension_id: 'context7', state: 'connected', connected_at: '2026-11-20T09:00:00+08:00', last_error_code: null }, required_connector: null, missing_connection: false },
  { id: 'shopify', kind: 'connector', name: 'Shopify', description: '读取店铺商品与订单，让专家基于店铺上下文工作', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: 'v1.2', latest_version: 'v1.2', install_state: 'installed', enabled: true, used_by_expert_count: 1, used_by_inbox: false, global_usage_count: 21000, connection: { id: 'cn-sh', extension_id: 'shopify', state: 'error', connected_at: '2026-10-08T10:00:00+08:00', last_error_code: 'token_expired' }, required_connector: null, missing_connection: false },
];

/** Market fixtures: same five as the live mock, kept local so the scheme boards render without the API. */
export const MARKET_EXT: ExtensionItem[] = [
  { id: 'ai-site', kind: 'plugin', name: 'AI 建站', description: '从零开始打造一个真实、专业、可上线的网站，只需与 AI 对话', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: null, latest_version: 'v1.0', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 56000, connection: null, required_connector: null, missing_connection: false },
  { id: 'seo-geo', kind: 'plugin', name: 'SEO-GEO 工具箱', description: '关键词规划、分析与研究，多源机会矩阵与竞品缺口', publisher_tier: 'community_reviewed', access: 'none', billing_note: null, installed_version: null, latest_version: 'v2.3', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 9800, connection: null, required_connector: null, missing_connection: false },
  { id: 'tiktok-shop', kind: 'connector', name: 'TikTok Shop', description: '读取 TikTok Shop 商品、订单与达人带货数据', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: null, latest_version: 'v1.0', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 6300, connection: null, required_connector: null, missing_connection: false },
  { id: 'amazon-ads', kind: 'connector', name: 'Amazon 广告', description: '读取广告报表与投放数据，让专家基于投放表现给建议', publisher_tier: 'official', access: 'read_only', billing_note: null, installed_version: null, latest_version: 'v0.9', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 7400, connection: { id: 'cn-az', extension_id: 'amazon-ads', state: 'not_connected', connected_at: null, last_error_code: null }, required_connector: null, missing_connection: false },
  { id: 'xlsx', kind: 'plugin', name: '表格', description: '把 XLSX 表格处理能力集成进来：创建、数据分析、公式计算', publisher_tier: 'official', access: 'none', billing_note: null, installed_version: null, latest_version: 'v1.5', install_state: 'not_installed', enabled: false, used_by_expert_count: 0, used_by_inbox: false, global_usage_count: 38000, connection: null, required_connector: null, missing_connection: false },
];

/** Accio-style status badges computed from the item. */
export function extBadges(e: ExtensionItem): Array<{ label: string; tone: TagTone }> {
  const b: Array<{ label: string; tone: TagTone }> = [];
  if (e.installed_version && e.latest_version && e.installed_version !== e.latest_version) b.push({ label: '可更新', tone: 'success' });
  const installed = e.install_state === 'installed' || e.install_state === 'disabled';
  if (installed && e.kind === 'connector' && e.connection && e.connection.state !== 'connected')
    b.push(e.connection.state === 'not_connected' ? { label: '未连接', tone: 'warning' } : { label: '连接已失效', tone: 'danger' });
  return b;
}

export interface AuthRow { name: string; kind: string; source: string; scope: string; state: string; tone: TagTone; usedBy: string; action: string }
export const AUTH_ROWS: AuthRow[] = [
  { name: 'GitHub', kind: '连接器', source: 'Sage 官方', scope: '只读：仓库、Issue、PR', state: '未连接', tone: 'warning', usedBy: '2 位专家', action: '连接' },
  { name: 'Shopify', kind: '连接器', source: 'Sage 官方', scope: '只读：商品、订单', state: '连接已失效', tone: 'danger', usedBy: '1 位专家', action: '重新连接' },
  { name: 'Context7', kind: '连接器', source: 'Sage 官方', scope: '只读：官方文档检索', state: '已连接', tone: 'success', usedBy: '1 位专家', action: '断开' },
];

export const MINE_USED = [
  { id: 'content-review', icon: 'image' as const, title: '工业级内容审核', meta: '上次运行 2026-12-01 · 首次免费试用 · 未扣 credits', action: '再次使用' },
];
export const MINE_ASKED = [
  { id: 'storyboard', icon: 'file' as const, title: '商品分镜', meta: '已登记 · 上架后通知你', action: '' },
  { id: 'ad-diagnosis', icon: 'megaphone' as const, title: '广告诊断', meta: '已登记 · 上架后通知你', action: '' },
];
