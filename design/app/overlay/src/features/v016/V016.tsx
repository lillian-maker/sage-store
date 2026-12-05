import type { MouseEvent } from 'react';
import { Button } from '../../components/Button/Button';
import { IconTile } from '../../components/IconTile/IconTile';
import { EmptyState, ErrorBanner, LoadingState, Toast } from '../../components/States/States';
import { Card, INSTALLED, KIND_ICON, MARKET_PLUGINS, UCard, type Kind } from '../unified/ext';
import { extensionsHeadHtml, settingsHtml, sidebarHtml, toplineHtml, VENDOR_WORKFLOWS, type AccountState, type ExtKind, type NavLabel } from './markup';
import { STATUS_LABEL, STATUS_TONE, WORKFLOWS } from '../store/data';
import './v016.css';
import './extra.css';

function activeFor(pathname: string): NavLabel | null {
  if (pathname === '/v016/settings') return null;
  if (pathname.startsWith('/v016/') || pathname.startsWith('/extensions')) return '扩展';
  if (pathname === '/tasks/new') return '新任务';
  if (pathname === '/tasks/active') return '进行中';
  if (pathname.startsWith('/inbox')) return '收件';
  if (pathname.startsWith('/artifacts')) return '成果';
  if (pathname.startsWith('/experts')) return '专家';
  if (pathname.startsWith('/knowledge')) return '知识中心';
  if (pathname.startsWith('/automations')) return '自动化';
  return null;
}

/** Static markup routes through data-href attributes. */
const hrefClick = (navigate?: (to: string) => void) => (e: MouseEvent) => {
  const href = (e.target as HTMLElement).closest<HTMLElement>('[data-href]')?.dataset.href;
  if (href && navigate) navigate(href);
};

export function V016Sidebar({ pathname, navigate }: { pathname: string; navigate?: (to: string) => void }) {
  const acct = (new URLSearchParams(window.location.search).get('acct') ?? 'closed') as AccountState;
  return <div className="sage-desktop v016-side" data-content-width="standard" data-font-style="sans" onClick={hrefClick(navigate)} dangerouslySetInnerHTML={{ __html: sidebarHtml({ active: activeFor(pathname), account: acct, settings: pathname === '/v016/settings' }) }} />;
}

/** 智能体 is empty for now and shows “-” (LL 12-03). */
const COUNTS: Partial<Record<ExtKind, number | string>> = {
  workflow: WORKFLOWS.length,
  ...Object.fromEntries((['plugin', 'skill', 'connector'] as Kind[]).map((k) => [k, INSTALLED.filter((i) => i.kind === k).length])),
  agent: '-',
};
const MARKET_COUNTS: Partial<Record<ExtKind, number>> = { workflow: VENDOR_WORKFLOWS.length, plugin: MARKET_PLUGINS.length };

const Raw = ({ html }: { html: string }) => <div style={{ display: 'contents' }} dangerouslySetInnerHTML={{ __html: html }} />;

/**
 * Review states for the design boards (?state=), built only from the code snapshot's States components and copy
 * (app/src/components/States/States.tsx, features/extensions/ExtensionsBoard.tsx:136-147, screens/extensions-extensionId/index.tsx:43-92).
 */
export type ViewState = 'loading' | 'error' | 'refresh' | 'empty' | 'undo' | 'busy' | 'fail';
const VIEW_STATES: ViewState[] = ['loading', 'error', 'refresh', 'empty', 'undo', 'busy', 'fail'];
export function viewState(): ViewState | null {
  const s = new URLSearchParams(window.location.search).get('state') as ViewState | null;
  return s && VIEW_STATES.includes(s) ? s : null;
}
const noop = () => undefined;
/** The active tab's count is unknown while its list is loading or failed, and zero when it is empty. */
function stateCounts<T extends Partial<Record<ExtKind, number | string>>>(counts: T, kind: ExtKind, state: ViewState | null): T {
  if (state === 'loading' || state === 'error') return { ...counts, [kind]: undefined };
  if (state === 'empty') return { ...counts, [kind]: 0 };
  return counts;
}

/** Bottom-right toast at the shell position (shell.css:8); onClose is a no-op so the board keeps it on screen. */
export function StateToast({ tone, message, actionLabel }: { tone: 'undo' | 'failure'; message: string; actionLabel?: string }) {
  return (
    <div style={{ position: 'fixed', right: 24, bottom: 24, zIndex: 120 }}>
      <Toast tone={tone} message={message} {...(actionLabel ? { actionLabel, onAction: noop } : {})} onClose={noop} />
    </div>
  );
}

function Page({ head, label, noun, state, toast, bell, navigate, children }: { head: string; label: string; noun: string; state?: ViewState | null; toast?: React.ReactNode; bell: boolean; navigate?: ((to: string) => void) | undefined; children: React.ReactNode }) {
  const body =
    state === 'loading' ? (
      <div className="sg-dstate"><LoadingState rows={3} /></div>
    ) : state === 'error' ? (
      <div className="sg-dstate">
        {/* DESIGN.md StatePanel, tone unavailable: a failed read never looks like an empty list and always offers 重试. */}
        <div className="sg-state" role="status" data-tone="unavailable">
          <IconTile icon="info" size={44} tone="neutral" shape="rounded" />
          <div className="sg-state__title">{`${noun}暂时无法读取`}</div>
          <div className="sg-state__desc">列表没有读出来，已有内容不受影响。</div>
          <div className="sg-state__actions"><Button variant="secondary" size={36} label="重试" onClick={noop} /></div>
        </div>
      </div>
    ) : state === 'empty' ? (
      <div className="sg-dstate"><EmptyState icon="puzzle" title="还没有安装扩展" description="到市场安装插件、技能或连接器。" /></div>
    ) : (
      <>
        {state === 'refresh' && <ErrorBanner message={`${noun}列表刷新失败`} onRetry={noop} />}
        <section className="preset-skills v016-ucards" aria-label={label}>
          <div className="market-snapshot-grid" role="region" aria-label={`${label}清单`}>
            {children}
          </div>
        </section>
      </>
    );
  return (
    <div className="sage-desktop v016-main" data-content-width="standard" data-font-style="sans" onClick={hrefClick(navigate)}>
      <div className="product-surface" aria-label="Sage 桌面">
        <div className="home-page">
          <Raw html={toplineHtml(bell)} />
          <section className="extensions-page" aria-label="扩展管理">
            <Raw html={head} />
            {body}
          </section>
        </div>
      </div>
      {toast}
    </div>
  );
}
const USE_TO = '/tasks/t1?s=quote';

/** 扩展管理 (A01), Sage 自有 view: five categories, one card skeleton. */
export function V016Extensions({ selected, bell = true, kind = 'workflow', navigate }: { selected?: string; bell?: boolean; kind?: ExtKind; navigate?: (to: string) => void }) {
  const go = (to: string) => navigate?.(to);
  const label = kind === 'workflow' ? '工作流' : kind === 'agent' ? '智能体' : '扩展';
  const state = selected ? null : viewState();
  const items = INSTALLED.filter((i) => i.kind === kind).map((it, i) => (state === 'undo' && i === 0 ? { ...it, ctrl: 'off' as const } : it));
  const toast = state === 'undo' && items[0] ? <StateToast tone="undo" message={`已停用“${items[0].name}”`} actionLabel="撤销" /> : state === 'fail' && items[0] ? <StateToast tone="failure" message={`「${items[0].name}」停用失败，请重试`} actionLabel="重试" /> : undefined;
  return (
    <Page head={extensionsHeadHtml(kind, stateCounts(COUNTS, kind, state))} label={label} noun={kind === 'workflow' ? '工作流' : '扩展'} state={state} toast={toast} bell={bell} navigate={navigate}>
      {kind === 'workflow'
        ? WORKFLOWS.map((w) => (
            <UCard
              key={w.id}
              icon={w.icon}
              name={w.name}
              tag={{ text: STATUS_LABEL[w.status], tone: STATUS_TONE[w.status] }}
              desc={w.card}
              action={w.status === 'preparing' ? { label: '登记需求' } : { label: '免费试用', onClick: () => go(USE_TO) }}
              selected={selected === w.id}
              onDetail={() => go(`/v016/extensions/${w.id}`)}
            />
          ))
        : items.map((it) => <Card key={it.id} it={it} selected={selected === it.id} onOpen={() => go(`/v016/extensions/${it.id}?kind=${kind}`)} />)}
    </Page>
  );
}

/** 扩展管理, 市场 view: same page, 已安装 top-right, 工作流 / 插件 only. */
export function V016Market({ kind = 'workflow', selected, navigate }: { kind?: 'workflow' | 'plugin'; selected?: string; navigate?: (to: string) => void }) {
  const go = (to: string) => navigate?.(to);
  const state = selected ? null : viewState();
  const toast = state === 'fail' ? <StateToast tone="failure" message="「Nexscope」安装失败，请重试" actionLabel="重试" /> : undefined;
  // 市场 › 工作流 before phase 4: no listings yet, count 0, no empty-state copy (LL).
  const pre4 = kind === 'workflow' && new URLSearchParams(window.location.search).has('pre4');
  const counts = pre4 ? { ...MARKET_COUNTS, workflow: 0 } : MARKET_COUNTS;
  return (
    <Page head={extensionsHeadHtml(kind, stateCounts(counts, kind, state), 'market')} label={kind === 'workflow' ? '市场工作流' : '市场插件'} noun={kind === 'workflow' ? '工作流' : '扩展'} state={state} toast={toast} bell navigate={navigate}>
      {pre4
        ? null
        : kind === 'workflow'
        ? VENDOR_WORKFLOWS.map((v) => (
            <UCard
              key={v.id}
              icon={KIND_ICON.workflow}
              name={v.name}
              vendor={v.vendor}
              tag={{ text: '认证供应商', tone: 'success' }}
              desc={v.card}
              facts={[
                ['价格', v.price],
                ['交付物', v.outputs],
                ['需要的资料', v.needs],
              ]}
              action={{ label: '使用', onClick: () => go(USE_TO) }}
              selected={selected === v.id}
              onDetail={() => go(`/v016/market/${v.id}`)}
            />
          ))
        : MARKET_PLUGINS.map((it, i) => <Card key={it.id} it={it} market busy={state === 'busy' && i === 0} selected={selected === it.id} onOpen={() => go(`/v016/market/${it.id}?kind=plugin`)} />)}
    </Page>
  );
}

export function V016Settings() {
  return (
    <div className="sage-desktop v016-main" data-content-width="standard" data-font-style="sans">
      <div className="product-surface" aria-label="Sage 桌面" dangerouslySetInnerHTML={{ __html: settingsHtml() }} />
    </div>
  );
}
