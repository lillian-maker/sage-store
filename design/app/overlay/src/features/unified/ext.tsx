import { useEffect, useRef, type ReactNode } from 'react';
import { Button } from '../../components/Button/Button';
import { Icon, type IconName } from '../../components/Icon/Icon';
import { IconButton } from '../../components/IconButton/IconButton';
import { IconTile } from '../../components/IconTile/IconTile';
import { StepMarker } from '../../components/StepMarker/StepMarker';
import { Switch } from '../../components/Switch/Switch';
import { Tag, type TagTone } from '../../components/Tag/Tag';
import { MutedLabel } from '../experts/parts';
import type { VendorWorkflow } from '../v016/markup';
import '../extensions/board.css';
import './unified.css';

/** Cards and drawers of 扩展管理 / 市场 (spec v1.2 ch.8: one card skeleton for every category and both sources). Page shell stays A01. */
export type Kind = 'plugin' | 'skill' | 'connector' | 'agent';
export const KIND_LABEL: Record<Kind, string> = { plugin: '插件', skill: '技能', connector: '连接器', agent: '智能体' };
export const KIND_ICON: Record<Kind | 'workflow', IconName> = { workflow: 'layers', plugin: 'puzzle', skill: 'zap', connector: 'globe', agent: 'users' };

export interface Item {
  id: string;
  kind: Kind;
  name: string;
  /** Version · source; shown in the detail drawer only (8.4). */
  meta: string;
  desc: string;
  /** on / off: install switch (plugin, skill); install: market plugin; connected / connect / reconnect: connector state, acted on in the drawer. */
  ctrl: 'on' | 'off' | 'connected' | 'connect' | 'reconnect' | 'install';
  /** Usage and warnings; drawer only. */
  foot: Array<{ text: string; tone?: 'warn' | 'link' }>;
}

export const INSTALLED: Item[] = [
  { id: 'ppt', kind: 'plugin', name: 'PPT 生成', meta: 'v2.1 · 官方', desc: '把报告和结论排成可编辑的演示文稿。', ctrl: 'on', foot: [{ text: '用于 4 位专家' }] },
  { id: 'sheet', kind: 'plugin', name: '表格处理', meta: 'v1.4 · 官方', desc: '读取、清洗和汇总 Excel / CSV 数据。', ctrl: 'on', foot: [{ text: '用于 6 位专家' }] },
  { id: 'landscape', kind: 'skill', name: '竞品格局分析', meta: 'v1.3 · 官方', desc: '从类目页、评论和价格中整理竞品格局与差异点。', ctrl: 'on', foot: [{ text: '用于 3 位专家' }] },
  { id: 'pricing', kind: 'skill', name: '定价策略', meta: 'v1.1 · 官方', desc: '根据价格带与成本边界给出定价区间与理由。', ctrl: 'on', foot: [{ text: '用于 2 位专家' }] },
  { id: 'sales', kind: 'skill', name: '销量估算', meta: 'v1.0 · 官方', desc: '估算竞品月销量，需要 Jungle Scout 连接器。', ctrl: 'on', foot: [{ text: '缺少连接', tone: 'warn' }] },
  { id: 'amazon-kw', kind: 'skill', name: 'Amazon 关键词研究', meta: 'v2.0 · 官方', desc: '挖掘搜索词与类目机会，输出关键词清单。', ctrl: 'on', foot: [{ text: '缺少连接', tone: 'warn' }] },
  { id: 'de-proof', kind: 'skill', name: '德语本地化校对', meta: 'v1.2 · 社区已审核', desc: '按德语市场的用词习惯校对 Listing 与广告文案。', ctrl: 'off', foot: [{ text: '已停用' }] },
  { id: 'seller', kind: 'connector', name: 'Amazon Seller Central', meta: 'v2.3 · 官方 · 只读', desc: '读取订单、库存、广告与店铺绩效数据。', ctrl: 'connected', foot: [{ text: '用于 6 位专家' }] },
  { id: 'mail', kind: 'connector', name: '企业邮箱', meta: 'v1.2 · 官方 · 只读', desc: '把需要处理的邮件整理进收件。', ctrl: 'connected', foot: [{ text: '用于收件' }] },
  { id: 'feishu', kind: 'connector', name: '飞书', meta: 'v1.0 · 官方 · 只读', desc: '同步群消息到收件，可引用飞书文档。', ctrl: 'reconnect', foot: [{ text: '连接已失效', tone: 'warn' }] },
  { id: 'js', kind: 'connector', name: 'Jungle Scout', meta: 'v1.8 · 第三方 · 只读', desc: '竞品销量估算与关键词数据。', ctrl: 'connect', foot: [{ text: '未连接 · 只读权限' }] },
];

/** 市场 › 插件: the eight entries of installed App 0.1.16 (dom_market.html). 卡片只有名称与介绍，不放供应商（LL 12-03）。 */
export const MARKET_PLUGINS: Item[] = [
  { id: 'dsh-plugin-seller-protocol', kind: 'plugin', name: 'Seller Protocol', meta: '社区 · 社区验证', desc: '覆盖选品、广告、合规与利润核算的亚马逊运营全流程方法论', ctrl: 'install', foot: [{ text: '预装' }] },
  { id: 'dsh-experimental-translator', kind: 'plugin', name: 'Translator', meta: '官方', desc: '跨语种商品标题、详情与客服话术翻译', ctrl: 'install', foot: [{ text: '预装' }] },
  { id: 'nexscope', kind: 'plugin', name: 'Nexscope', meta: '社区 · 社区验证', desc: '一个插件覆盖选品、竞品、关键词与多平台数据采集', ctrl: 'install', foot: [{ text: '推荐' }] },
  { id: 'browser-skill', kind: 'plugin', name: 'BrowserSkill', meta: '社区 · 社区验证', desc: '复用已登录会话抓取店铺后台、广告后台与平台页面', ctrl: 'install', foot: [{ text: '推荐' }] },
  { id: 'dsh-im', kind: 'plugin', name: 'DSH-IM 多平台消息', meta: '社区 · 未验证', desc: '把客服与群运营消息接到统一会话，多平台店铺不用逐个盯后台', ctrl: 'install', foot: [{ text: '推荐' }] },
  { id: 'modlens', kind: 'plugin', name: 'ModLens 图片结构化', meta: '社区 · 未验证', desc: '把竞品详情页截图、包装图与质检图转成可检索结构化数据', ctrl: 'install', foot: [{ text: '推荐' }] },
  { id: 'dsh-web-search-pro', kind: 'plugin', name: 'Web Search Pro', meta: '社区 · 未验证', desc: '站外舆情、竞品声量与关键词趋势的一体化检索', ctrl: 'install', foot: [{ text: '推荐' }] },
  { id: 'dsh-univer-office', kind: 'plugin', name: 'Univer Office', meta: '社区 · 未验证', desc: '运营报表、选品清单与对账表的直接读写与导出', ctrl: 'install', foot: [{ text: '推荐' }] },
];

export interface CardTag { text: string; tone: TagTone }
const CONN_TAG: Partial<Record<Item['ctrl'], CardTag>> = {
  connected: { text: '已连接', tone: 'success' },
  connect: { text: '未连接', tone: 'neutral' },
  reconnect: { text: '需重新连接', tone: 'warning' },
};
/** 标签 by category (LL 12-03): plugin / skill = source, connector = connection state. */
export const itemTag = (it: Item): CardTag | undefined =>
  it.kind === 'connector' ? CONN_TAG[it.ctrl] : it.meta.includes('官方') ? { text: '官方', tone: 'info' } : { text: '社区', tone: 'neutral' };

/** Keep the last 4 chars together so a wrapped line never ends in 1–2 orphan CJK chars. */
export const tail = (s: string, n = 4) => (s.length <= n ? s : <>{s.slice(0, -n)}<span className="sg-tail">{s.slice(-n).replace(/ /g, '\u00a0')}</span></>);

export interface UCardProps {
  icon: IconName;
  name: string;
  /** 供应商 (market cards). */
  vendor?: string;
  tag?: CardTag;
  desc: string;
  /** Top-right control: install switch or 安装. */
  ctrl?: ReactNode;
  /** Market workflow facts: 价格 / 交付物 / 需要的资料. */
  facts?: Array<[string, string]>;
  /** Bottom-right action: 使用 / 登记需求. */
  action?: { label: string; onClick?: () => void };
  selected?: boolean;
  onDetail?: () => void;
}

/** The one card of 扩展管理 and 市场: only the buttons are clickable, not the card (LL 12-03). */
export function UCard({ icon, name, vendor, tag, desc, ctrl, facts, action, selected, onDetail }: UCardProps) {
  return (
    <article className={`sg-xcard sg-ucard${selected ? ' is-selected' : ''}`} aria-label={name}>
      <div className="sg-ucard__head">
        <IconTile icon={icon} size={36} tone="neutral" shape="rounded" />
        <div className="sg-ucard__name">
          <b className="truncate" title={name}>{name}</b>
          {(vendor || tag) && (
            <div className="sg-ucard__sub">
              {vendor && <span className="truncate">{vendor}</span>}
              {tag && <Tag label={tag.text} tone={tag.tone} size={18} />}
            </div>
          )}
        </div>
        {ctrl && <div className="sg-ucard__ctrl">{ctrl}</div>}
      </div>
      <p className="sg-xcard__desc">{tail(desc)}</p>
      {facts && (
        <dl className="sg-ucard__facts">
          {facts.map(([k, v]) => (
            <div key={k}>
              <dt>{k}</dt>
              <dd>{tail(v)}</dd>
            </div>
          ))}
        </dl>
      )}
      <div className="sg-ucard__actions">
        <button type="button" className="sg-ucard__detail" aria-label={`查看 ${name} 详情`} onClick={onDetail}>
          查看详情
        </button>
        {action && <Button variant="secondary" size={32} label={action.label} {...(action.onClick ? { onClick: action.onClick } : {})} />}
      </div>
    </article>
  );
}

function Ctrl({ it, busy }: { it: Item; busy?: boolean }) {
  if (it.ctrl === 'on' || it.ctrl === 'off') return <Switch checked={it.ctrl === 'on'} label={`${it.ctrl === 'on' ? '停用' : '启用'} ${it.name}`} />;
  if (it.ctrl === 'install') return <Button variant="secondary" size={32} label="安装" busy={busy} />;
  return null;
}

/** 扩展管理 card for a plugin / skill / connector, or a 市场 › 插件 card (名称与介绍 only, 安装, no tag, LL 12-03). */
export function Card({ it, selected, onOpen, market = false, busy }: { it: Item; selected?: boolean; onOpen?: () => void; market?: boolean; busy?: boolean }) {
  const ctrl = it.kind === 'connector' ? undefined : <Ctrl it={it} busy={busy} />;
  const tag = market ? undefined : itemTag(it);
  return (
    <UCard
      icon={KIND_ICON[it.kind]}
      name={it.name}
      {...(tag ? { tag } : {})}
      desc={it.desc}
      {...(ctrl ? { ctrl } : {})}
      {...(selected !== undefined ? { selected } : {})}
      {...(onOpen ? { onDetail: onOpen } : {})}
    />
  );
}

function useDrawer(onClose: () => void) {
  const ref = useRef<HTMLElement>(null);
  useEffect(() => {
    ref.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);
  return ref;
}

/** Extension detail drawer (spec 8.6). Usage, warnings and connect actions live here, not on the card. */
export function ExtDrawer({ it, onClose, busy, error }: { it: Item; onClose: () => void; busy?: boolean; error?: string }) {
  const kw = it.id === 'amazon-kw';
  const used = it.foot.find((f) => f.text.startsWith('用于'))?.text;
  const notInstalled = it.ctrl === 'install';
  const conn = it.kind === 'connector' && it.ctrl !== 'connected' ? (it.ctrl === 'reconnect' ? '重新连接' : '连接（只读）') : null;
  const ref = useDrawer(onClose);
  let n = 1;
  return (
    <aside ref={ref} className="sg-xdrawer sg-udrawer" role="dialog" aria-modal="true" aria-label={`${it.name} 详情`} tabIndex={-1}>
      <div className="sg-xdrawer__body">
        <div className="sg-xdrawer__head">
          <IconTile icon={KIND_ICON[it.kind]} size={36} tone="neutral" shape="rounded" />
          <div className="sg-xdrawer__title">
            <b>{it.name}</b>
            <span>{KIND_LABEL[it.kind]} · {it.meta}</span>
          </div>
          <IconButton icon="x" size={28} variant="ghost" label="关闭" onClick={onClose} />
        </div>
        <p className="sg-udrawer__lead">{kw ? tail('挖掘搜索词与类目机会，输出关键词清单。用于 1 位专家：觅位。', 6) : tail(used ? `${it.desc}${used}。` : it.desc, 6)}</p>
        <MutedLabel>启用步骤</MutedLabel>
        <div className="sg-xstep">
          <StepMarker index={n++} state={notInstalled ? 'current' : 'done'} shape="circle" size={20} />
          <div className="sg-xstep__text">
            <b>安装</b>
            <span>{notInstalled ? '安装后出现在扩展管理的插件列表' : '已加入你的扩展列表'}</span>
            {notInstalled && (
              <span className="sg-xstep__act">
                <Button variant="secondary" size={32} label="安装" busy={busy} />
              </span>
            )}
            {notInstalled && error && <span className="sg-xstep__err" role="alert">{error}</span>}
          </div>
        </div>
        {(kw || conn) && (
          <div className="sg-xstep">
            <StepMarker index={n++} state="current" shape="circle" size={20} />
            <div className="sg-xstep__text">
              <b>{kw ? '连接 Amazon 广告' : `连接 ${it.name}`}</b>
              <span>{kw ? tail('只读：读取搜索词报告与广告活动表现。不会修改出价或预算。', 10) : it.ctrl === 'reconnect' ? '连接已失效，重新授权后恢复同步。' : '只读权限，授权后专家才能读取。'}</span>
              <span className="sg-xstep__act">
                <Button variant="secondary" size={32} label={kw ? '连接（只读）' : conn!} busy={busy && !kw} />
              </span>
              {!kw && error && <span className="sg-xstep__err" role="alert">{error}</span>}
            </div>
          </div>
        )}
        <div className="sg-xstep">
          <StepMarker index={n++} state="static" shape="circle" size={20} />
          <div className="sg-xstep__text">
            <b>在任务中授权</b>
            <span>{tail('专家第一次使用时，会通过确认卡请你授权本次调用。')}</span>
          </div>
        </div>
        {kw && (
          <>
            <MutedLabel>权限清单</MutedLabel>
            {[
              ['读取搜索词报告', '只读'],
              ['读取广告活动表现', '只读'],
              ['修改出价、预算', '写入暂未开放'],
            ].map(([k, v]) => (
              <div key={k} className="sg-ukv">
                <span>{k}</span>
                <span className={v === '只读' ? 'sg-ukv__ok' : 'sg-ukv__off'}>{v}</span>
              </div>
            ))}
          </>
        )}
        <button type="button" className="sg-dlabel sg-ufold">
          <span>版本历史</span>
          <span className="sg-dlabel__right">
            <Icon name="chevron-right" size={12} />
          </span>
        </button>
      </div>
    </aside>
  );
}

/** 市场 › 工作流 detail drawer: same shell as ExtDrawer; 使用 starts a task directly, the workflow does not join the default list (LL 12-03). */
export function VendorDrawer({ v, onClose, onUse }: { v: VendorWorkflow; onClose: () => void; onUse?: () => void }) {
  const ref = useDrawer(onClose);
  return (
    <aside ref={ref} className="sg-xdrawer sg-udrawer" role="dialog" aria-modal="true" aria-label={`${v.name} 详情`} tabIndex={-1}>
      <div className="sg-xdrawer__body">
        <div className="sg-xdrawer__head">
          <IconTile icon={KIND_ICON.workflow} size={36} tone="neutral" shape="rounded" />
          <div className="sg-xdrawer__title">
            <b>{v.name}</b>
            <span>工作流 · {v.vendor}</span>
          </div>
          <IconButton icon="x" size={28} variant="ghost" label="关闭" onClick={onClose} />
        </div>
        <div className="sg-udrawer__tags">
          <Tag label="认证供应商" tone="success" size={18} />
        </div>
        <p className="sg-udrawer__lead">{tail(v.oneLiner, 6)}</p>
        <div className="sg-udrawer__actions">
          <Button variant="primary" size={32} label="使用" {...(onUse ? { onClick: onUse } : {})} />
        </div>
        {[
          ['价格', `${v.price}（占位价）`],
          ['交付物', v.outputs],
          ['需要的资料', v.needs],
        ].map(([k, val]) => (
          <div key={k} className="sg-ukv sg-ukv--top">
            <span>{k}</span>
            <span className="sg-ukv__val">{tail(val!)}</span>
          </div>
        ))}
        <p className="sg-udrawer__note">交付合格才扣 credits，交付后 3 天内可申诉。</p>
      </div>
    </aside>
  );
}
