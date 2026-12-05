import { useEffect, useRef, useState } from 'react';
import { Button } from '../../components/Button/Button';
import { Icon } from '../../components/Icon/Icon';
import { IconButton } from '../../components/IconButton/IconButton';
import { IconTile } from '../../components/IconTile/IconTile';
import { Tag } from '../../components/Tag/Tag';
import { Toast } from '../../components/States/States';
import type { ScreenProps } from '../../app/router';
import { MutedLabel } from '../experts/parts';
import { tail } from '../unified/ext';
import { PROMPT, STATUS_LABEL, STATUS_TONE, perUnit, type Workflow } from './data';

/** Keep the last 4 chars together so a wrapped line never ends in 1–2 orphan CJK chars. */
const tailKeep = (s: string, n = 4) =>
  s.length <= n ? s : <>{s.slice(0, -n)}<span className="sg-tail">{s.slice(-n).replace(/ /g, '\u00a0')}</span></>;

export function WorkflowCard({ w, selected, onOpen }: { w: Workflow; selected: boolean; onOpen: () => void }) {
  return (
    <article className={`sg-xcard${selected ? ' is-selected' : ''}`} role="button" tabIndex={0} onClick={onOpen}>
      <div className="sg-xcard__head">
        <IconTile icon={w.icon} size={36} tone="neutral" shape="rounded" />
        <span className="sg-xcard__name">
          <b className="truncate">{w.name}</b>
          <span className="truncate">{w.source}</span>
        </span>
        <span className="sg-xcard__ctrl">
          <Tag label={STATUS_LABEL[w.status]} tone={STATUS_TONE[w.status]} size={20} />
        </span>
      </div>
      <p className="sg-xcard__desc">{tailKeep(w.card)}</p>
      <div className="sg-xcard__foot">
        <span className="sg-store__price">{perUnit(w)}</span>
        {w.status !== 'preparing' && w.trial !== '—' && <span>{w.trial}</span>}
        {w.status === 'preparing' && <span>可登记需求</span>}
      </div>
    </article>
  );
}

export function AskCard() {
  return (
    <article className="sg-xcard sg-xcard--ask">
      <div className="sg-xcard__head">
        <IconTile icon="plus" size={36} tone="neutral" shape="rounded" />
        <span className="sg-xcard__name">
          <b className="truncate">没有找到需要的工作流？</b>
          <span className="truncate">告诉我们你要的结果</span>
        </span>
      </div>
      <p className="sg-xcard__desc">描述要交付的结果，上架后通知你</p>
      <div className="sg-xcard__foot">
        <span>登记需求</span>
      </div>
    </article>
  );
}

/** Circled "!" that reveals a note on click, instead of a standing line of helper text. */
export function NoteTip({ label, note, open: initial = false, align = 'start' }: { label: string; note: string; open?: boolean; align?: 'start' | 'end' }) {
  const [open, setOpen] = useState(initial);
  return (
    <span className={`sg-notetip${open ? ' is-open' : ''}${align === 'end' ? ' is-end' : ''}`}>
      <button type="button" className="sg-notetip__btn" aria-label={label} aria-expanded={open} onClick={() => setOpen((o) => !o)}>
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" aria-hidden="true">
          <path d="M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0m-9-5v6m0 3v1" />
        </svg>
      </button>
      {open && <span className="sg-notetip__bubble" role="tooltip">{note}</span>}
    </span>
  );
}

export function WorkflowDrawer({ w, onClose, navigate, primaryLabel = '免费试用', primaryTo, detailsOpen = false, copiedOpen = false }: { w: Workflow; onClose: () => void; navigate: ScreenProps['navigate']; primaryLabel?: string; primaryTo?: string; detailsOpen?: boolean; copiedOpen?: boolean }) {
  const preparing = w.status === 'preparing';
  const [open, setOpen] = useState(detailsOpen);
  const [copied, setCopied] = useState(copiedOpen);
  const [toast, setToast] = useState(copiedOpen);
  const ref = useRef<HTMLElement>(null);
  useEffect(() => {
    ref.current?.focus();
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);
  const copy = () => {
    void navigator.clipboard?.writeText(PROMPT).catch(() => undefined);
    setCopied(true);
    setToast(true);
  };
  return (
    <aside ref={ref} className="sg-xdrawer" role="dialog" aria-modal="true" aria-label="工作流详情" tabIndex={-1}>
      <div className="sg-xdrawer__body">
        <div className="sg-xdrawer__head">
          <IconTile icon={w.icon} size={36} tone="neutral" shape="rounded" />
          <div className="sg-xdrawer__title">
            <b>{w.name}</b>
            <span>{`工作流 · ${w.source}`}</span>
          </div>
          <Tag label={STATUS_LABEL[w.status]} tone={STATUS_TONE[w.status]} size={22} />
          <IconButton icon="x" size={28} variant="ghost" label="关闭" onClick={onClose} />
        </div>
        <p className="sg-store__lead">{w.oneLiner}</p>
        <div className="sg-store__pricebox">
          <div>
            <b>{perUnit(w)}</b>
            <span className="sg-store__trial">{w.trial}</span>
          </div>
          <span>占位价 · 交付合格才扣 credits，交付后 3 天内可申诉</span>
        </div>
        <div className="sg-store__actions">
          {preparing ? (
            <Button variant="primary" size={32} label="登记需求" />
          ) : (
            <Button variant="primary" size={32} label={primaryLabel} onClick={() => navigate(primaryTo ?? '/tasks/t1?s=quote')} />
          )}
          {!preparing && <Button variant="secondary" size={32} icon={copied ? 'check' : 'link'} label={copied ? '已复制' : '接入其他 AI 工具'} onClick={copy} />}
          <Button variant="ghost" size={32} trailingIcon="arrow-right" label="官网详情" />
        </div>
        <section className={`sg-fold${open ? ' is-open' : ''}`}>
          <button type="button" className="sg-fold__head" aria-expanded={open} aria-label={open ? '收起详情' : '查看详情'} onClick={() => setOpen((o) => !o)}>
            <b>查看详情</b>
            <Icon name="chevron-down" size={16} className="sg-fold__chev" />
          </button>
          {open && (
            <div className="sg-fold__body">
              <MutedLabel>输入</MutedLabel>
              <ul className="sg-store__list">{w.inputs.map((i) => <li key={i}>{i}</li>)}</ul>
              <MutedLabel>交付物</MutedLabel>
              <p className="sg-store__text">{w.outputs}</p>
              <MutedLabel>结果定义</MutedLabel>
              <div className="sg-store__kb">
                <div><span>算一次</span><p>{w.counts.join('；')}</p></div>
                <div><span>不收费</span><p>{w.free.join('；')}</p></div>
                <div><span>企业知识归责</span><p>按你确认的企业知识执行并标注出处</p></div>
                <div><span>怎么申诉</span><p>交付后 3 天内，在任务里点“申诉”</p></div>
              </div>
              <MutedLabel>依据的知识</MutedLabel>
              <div className="sg-store__kb">
                <div><span>平台场景知识</span><p>{tail(w.platformKb)}</p></div>
                <div><span>支持的企业知识</span><p>{w.enterpriseKb}</p></div>
              </div>
              <MutedLabel>样例</MutedLabel>
              <p className="sg-store__text">{w.sample}</p>
              <MutedLabel>预计耗时</MutedLabel>
              <p className="sg-store__text">{w.eta}</p>
              <MutedLabel>质量</MutedLabel>
              <p className="sg-store__text">{w.quality}</p>
              <MutedLabel>数据与隐私</MutedLabel>
              <p className="sg-store__text">读取你本次提交的资料；按账户隔离，不进公共库，不用于训练</p>
              <MutedLabel>所属场景与来源</MutedLabel>
              <p className="sg-store__text">{`${w.scene} · ${w.source}`}</p>
              <MutedLabel>不做什么</MutedLabel>
              <p className="sg-store__text">{w.notDo}</p>
              {!preparing && (
                <>
                  <MutedLabel>接入其他 AI 工具</MutedLabel>
                  <div className="sg-store__prompt">{PROMPT}</div>
                </>
              )}
            </div>
          )}
        </section>
      </div>
      {toast && (
        <div className="sg-shell__toast">
          {/* A pinned board state (?copied=1) keeps the toast so captures do not race the 5 s auto-dismiss. */}
          <Toast tone="undo" message="已复制提示词，粘贴到 AI 工具即可接入" detail="第一次调用时，在浏览器确认 8 位码" onClose={copiedOpen ? () => undefined : () => setToast(false)} />
        </div>
      )}
    </aside>
  );
}
