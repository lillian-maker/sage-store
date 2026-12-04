import { useEffect, useState } from 'react';
import { useNarrow } from '../../app/AppShell';
import type { ScreenProps } from '../../app/router';
import { ActionBar } from '../../components/ActionBar/ActionBar';
import { Button } from '../../components/Button/Button';
import { Card, CardHeader } from '../../components/Card/CardHeader';
import { ChoiceChip } from '../../components/ChoiceChip/ChoiceChip';
import { Composer } from '../../components/Composer/Composer';
import { ComposerContextBar } from '../../components/Composer/ComposerContextBar';
import { Icon } from '../../components/Icon/Icon';
import { InlineNotice } from '../../components/InlineNotice/InlineNotice';
import { Modal } from '../../components/Modal/Modal';
import { Tag } from '../../components/Tag/Tag';
import { TextField } from '../../components/TextField/TextField';
import { NoteTip } from '../../features/store/parts';
import { ChecklistItem } from '../../features/task/ChecklistItem';
import { MessageItem } from '../../features/task/MessageItem';
import { TaskHeaderBar } from '../../features/task/TaskHeaderBar';
import { TaskSidePanel, type SideTab } from '../../features/task/TaskSidePanel';
import { avatarOf, type TaskStep } from '../../features/task/model';
import '../tasks-taskId/detail.css';
import '../../features/approvals/approvals.css';
import '../../features/task/review.css';
import '../../features/store/store.css';

type S = 'quote' | 'input' | 'running' | 'cancelled' | 'delivered' | 'appeal' | 'appealed';
const ORDER: S[] = ['quote', 'input', 'running', 'delivered', 'appeal', 'appealed'];
const LEAD = '林溪';
const lead = avatarOf(LEAD);
const IMGS = ['主图-01.jpg', '主图-02.jpg', '场景-03.jpg', '场景-04.jpg', '细节-05.jpg'];
const SRC = ['/demo/main-01.jpg', '/demo/main-02.jpg', '/demo/scene-03.jpg', '/demo/scene-04.jpg', '/demo/detail-05.jpg'];

function step(id: string, order: number, title: string, status: string, activity: string | null, credits: number | null): TaskStep {
  return { id, order, stage: '', title, expert: { id: 'e1', name: LEAD, avatar_ref: null }, skill: null, status, required_extension: null, estimated_credits: credits, used_credits: 0, duration_seconds: status === 'done' ? 64 : null, started_at: null, finished_at: null, activity, inputs: [], depends_on: [], in_background: false, assist_experts: [], authorization_id: null, criteria_total: 0 } as unknown as TaskStep;
}

function stepsFor(s: S): TaskStep[] {
  const after = s === 'cancelled' ? 2 : ORDER.indexOf(s);
  const quoteDone = after >= 1;
  const runDone = after >= 3;
  // Upload and quote confirmation are the user's own steps, so they carry the user, not the lead expert.
  const byUser = (t: TaskStep) => ({ ...t, expert: { id: 'u1', name: '李琳', avatar_ref: null }, duration_seconds: null }) as TaskStep;
  return [
    byUser(step('s0', 1, '上传资料', 'done', null, null)),
    byUser(step('s1', 2, '确认报价', quoteDone ? 'done' : 'awaiting_user', quoteDone ? null : '等你确认报价', 0)),
    step('s2', 3, '逐张审核', runDone || s === 'cancelled' ? 'done' : s === 'input' ? 'awaiting_user' : s === 'running' ? 'running' : 'queued', s === 'input' ? '等你补充品类' : s === 'running' ? '第 3/5 张' : s === 'cancelled' ? '已取消 · 审完 2/5' : null, null),
    step('s3', 4, '交付与验收', runDone || s === 'cancelled' ? 'awaiting_user' : 'queued', s === 'cancelled' ? '等你验收 2 张' : !runDone ? null : s === 'appealed' ? '申诉中' : '等你验收', null),
  ];
}

export function QuoteCard({ s, onUse, tipOpen }: { s: S; onUse: () => void; tipOpen: boolean }) {
  const decided = s !== 'quote';
  return (
    <section className={`sg-approval sg-storecard${decided ? ' is-approved' : ''}`}>
      {decided ? (
        <div className="sg-storecard__status"><Icon name="check" size={14} />已确认报价 · 首次免费试用，本次不扣 credits</div>
      ) : (
        <div className="sg-approval__status"><Icon name="info" size={14} />需要你确认 · 工作流报价</div>
      )}
      <p className="sg-approval__title">用工作流「工业级内容审核」审核这 5 张图</p>
      <dl className="sg-approval__grid">
        <div><dt>交付物</dt><dd>每张图一份审核报告，另附汇总表</dd></div>
        <div><dt>本次依据</dt><dd>内容审核规则库 v0.3（场景知识为 AI 整理，尚未完成人工定稿）· 未挂载企业知识，按平台通用规范审核</dd></div>
        <div><dt>预计消耗</dt><dd>首次免费试用 5 张：本次 0 credit（原价 10 credits / 图，共 50 credits · 占位价）</dd></div>
        <div><dt className="sg-storecard__dt">credits<NoteTip label="计费说明" note="交付合格才扣 credits，交付后 3 天内可申诉" open={tipOpen} /></dt><dd>与 Sage 同一个 credits 钱包 · 余额 4,200 credits</dd></div>
        <div><dt>报价有效</dt><dd>30 分钟</dd></div>
      </dl>
      {!decided && (
        <div className="sg-storecard__actions">
          <Button variant="primary" size={32} icon="check" label="使用" onClick={onUse} />
          <Button variant="secondary" size={32} label="看详情" />
          <Button variant="ghost" size={32} label="不用了" />
        </div>
      )}
    </section>
  );
}

export function InputCard({ s, onSubmit }: { s: S; onSubmit: () => void }) {
  const [cat, setCat] = useState('吸奶器');
  const done = s !== 'input';
  return (
    <section className="sg-approval sg-storecard">
      {done ? (
        <div className="sg-storecard__status is-muted"><Icon name="check" size={14} />已补充：品类 吸奶器 · 平台通用规范</div>
      ) : (
        <div className="sg-approval__status"><Icon name="info" size={14} />需要补充输入</div>
      )}
      {!done && (
        <>
          <p className="sg-approval__title">运行前还缺两项，补齐后接着审核</p>
          <div className="sg-storecard__field">
            <span className="sg-storecard__label">品类（必填）</span>
            <div className="sg-storecard__chips">
              {['吸奶器', '婴幼儿用品', '其他'].map((c) => <ChoiceChip key={c} role="radio" size={30} label={c} selected={cat === c} onToggle={() => setCat(c)} />)}
            </div>
          </div>
          <div className="sg-storecard__field">
            <span className="sg-storecard__label">审核规范</span>
            <div className="sg-storecard__chips">
              <ChoiceChip role="radio" size={30} label="平台通用规范" selected />
              <ChoiceChip role="radio" size={30} label="随单上传我的规范" selected={false} />
            </div>
          </div>
          <div className="sg-storecard__actions">
            <Button variant="primary" size={32} label="补充并继续" onClick={onSubmit} />
            <Button variant="ghost" size={32} label="取消运行" />
            <span className="sg-storecard__hint">本次免费试用，取消不扣 credits</span>
          </div>
        </>
      )}
    </section>
  );
}

type Finding = { no: number; tone: 'bad' | 'unknown' | 'ok' | 'unbilled'; rule: string; cat: string; basis: string; verdict: string };
const FINDINGS: Finding[] = [
  { no: 1, tone: 'bad', rule: '主图出现“医用级”宣称，缺少资质依据', cat: '法务合规', basis: '主图-01 · 依据：场景规则 LG-012 · 平台规则', verdict: '不符合' },
  { no: 2, tone: 'bad', rule: '“100% 无痛”属绝对化用语', cat: '措辞', basis: '主图-01 · 依据：场景规则 WD-031', verdict: '不符合' },
  { no: 3, tone: 'unknown', rule: '暖光灯与婴儿头部距离：画面无参照物，测不准', cat: '设计常识', basis: '场景-03 · 依据：场景规则 DS-V07 · 距离规则不小于 1 米', verdict: '无法判断' },
  // Input that only fails once the run has started: no verdict, not billed (PRD 13.2).
  { no: 4, tone: 'unbilled', rule: '图片过暗，文字和细节无法辨认，本张不出审核结论', cat: '输入', basis: '细节-05 · 运行后发现图片不合格', verdict: '不合格 · 未计费' },
];

export function ReportCard({ cur, setCur }: { cur: number; setCur: (i: number) => void }) {
  return (
    <Card className="sg-report">
      <CardHeader
        icon="check"
        title="内容审核报告 · 5 张图"
        subtitle="工业级内容审核 · 12月2日 10:42 交付"
        tag={{ label: '不符合 2 · 无法判断 1 · 未计费 1', tone: 'warning', size: 24 }}
        actions={[{ variant: 'secondary', size: 28, label: '下载汇总表' }]}
      />
      <div className="sg-review__dims">
        {[['法务合规', 1], ['措辞', 1], ['平台规则', 0], ['设计常识', 1]].map(([n, c]) => (
          <span key={n} className="sg-review__dim">{n}<b className={Number(c) > 0 ? 'has-issues' : undefined}>{c}</b></span>
        ))}
        <span className="sg-review__dim">北美文化<b>本期未覆盖</b></span>
      </div>
      <div className="sg-report__imgs">
        {IMGS.map((f, i) => (
          <button key={f} type="button" className={`sg-report__img${cur === i ? ' is-current' : ''}`} onClick={() => setCur(i)}>
            <span className="sg-report__thumb">
              <img src={SRC[i]} alt={f} />
              {i === 0 && <><span className="sg-report__pin" style={{ left: 8, top: 10 }}>1</span><span className="sg-report__pin" style={{ right: 10, bottom: 14 }}>2</span></>}
              {i === 2 && <span className="sg-report__pin is-unknown" style={{ left: '30%', top: '58%' }}>3</span>}
            </span>
            <span className="sg-report__cap"><span className="truncate">{f}</span>{i === 0 ? <b>2 处</b> : i === 2 ? <b className="is-unknown">1 处</b> : i === 4 ? <b className="is-unknown">未计费</b> : <span>符合</span>}</span>
          </button>
        ))}
      </div>
      <div className="sg-report__findings">
        {FINDINGS.map((f) => (
          <div key={f.no} className="sg-report__row">
            <span className={`sg-report__no${f.tone === 'unknown' || f.tone === 'unbilled' ? ' is-unknown' : f.tone === 'ok' ? ' is-ok' : ''}`}>{f.no}</span>
            <span className="sg-report__rule"><b>{f.rule}</b><span>{f.basis}</span></span>
            <span className="sg-report__verdict">{f.cat}<Tag label={f.verdict} tone={f.tone === 'bad' ? 'danger' : 'warning'} size={18} /></span>
          </div>
        ))}
      </div>
      <div className="sg-report__foot">
        <button type="button" className="sg-report__fold" aria-expanded={false}>展开符合的 21 项<Icon name="chevron-down" size={12} /></button>
        <span>依据平台规则库，不构成法律意见</span>
      </div>
    </Card>
  );
}

export function SettleCard({ s, onAppeal }: { s: S; onAppeal: () => void }) {
  const appealed = s === 'appealed';
  return (
    <Card className="sg-delivery">
      <CardHeader icon={appealed ? 'clock' : 'check'} title="交付与申诉" subtitle={appealed ? '已提交 · 运营 2 个工作日内判定' : '首次免费试用 · 未扣 credits · 12月5日 10:42 前可申诉'} {...(appealed ? { tag: { label: '申诉中', tone: 'warning' as const, size: 22 as const } } : {})} />
      <div className="sg-delivery__list">
        <ChecklistItem checked label="4 张图各交付一份审核报告；细节-05 不合格，未计费" />
        <ChecklistItem checked={!appealed} label={appealed ? '申诉：场景-03 第 3 条“无法判断”应可判断' : '依据摘要：内容审核规则库 v0.3 · 未挂载企业知识 · 覆写 0 条'} />
      </div>
      {!appealed ? (
        <ActionBar
          variant="footer"
          hint="确认验收后申诉期提前结束"
          actions={[
            { variant: 'secondary', size: 32, label: '申诉', onClick: onAppeal },
            { variant: 'primary', size: 32, label: '确认验收' },
          ]}
        />
      ) : (
        <ActionBar variant="footer" hint="本次未扣 credits；申诉结论会写明理由" actions={[{ variant: 'secondary', size: 32, label: '补充材料' }]} />
      )}
    </Card>
  );
}

function AppealDialog({ onClose, onSubmit }: { onClose: () => void; onSubmit: () => void }) {
  const [units, setUnits] = useState<string[]>(['场景-03.jpg']);
  const [item, setItem] = useState('结论判错');
  return (
    <Modal onClose={onClose} label="申诉" className="sg-pbdialog" style={{ width: 460 }} initialFocus=".sg-appeal__title">
      <h2 className="sg-appeal__title" tabIndex={-1}>申诉这次交付</h2>
      <p className="sg-pbdialog__desc">工业级内容审核 · 12月5日 10:42 前可申诉。同一次运行只能提交一次申诉，之后可以补充材料。本次为首次免费试用，未扣 credits。</p>
      <span className="sg-pbdialog__label">申诉哪些图</span>
      <div className="sg-appeal__units">
        {IMGS.map((f) => <ChoiceChip key={f} size={28} label={f} selected={units.includes(f)} onToggle={() => setUnits((u) => (u.includes(f) ? u.filter((x) => x !== f) : [...u, f]))} />)}
      </div>
      <span className="sg-pbdialog__label">没做到的结果定义</span>
      <div className="sg-appeal__units">
        {['结论判错', '漏掉问题', '依据引用错误', '报告无法打开', '其他'].map((x) => <ChoiceChip key={x} role="radio" size={28} label={x} selected={item === x} onToggle={() => setItem(x)} />)}
      </div>
      <span className="sg-pbdialog__label">{item === '其他' ? '理由（选“其他”时必填）' : '理由'}</span>
      <TextField multiline rows={3} value="第 3 条：图里有婴儿床作参照物，距离可以测出，不应记为无法判断。" aria-label="申诉理由" />
      <Button variant="ghost" size={28} icon="paperclip" label="附图" />
      <div className="sg-pbdialog__footer">
        <span className="sg-pbdialog__hint">{`本次申诉：${units.join('、')} · 第 3 条 · ${item}`}</span>
        <Button variant="secondary" size={32} label="取消" onClick={onClose} />
        <Button variant="primary" size={32} label="提交申诉" onClick={onSubmit} />
      </div>
    </Modal>
  );
}

export default function Screen({ query, navigate }: ScreenProps) {
  const s = (query.get('s') as S) || 'quote';
  const [tab, setTab] = useState<SideTab>('progress');
  const [cur, setCur] = useState(0);
  const [railOpen, setRailOpen] = useState(false);
  // Below 1100px the side panel is an off-screen drawer; keep it out of the tab order until it is opened.
  const narrow = useNarrow(1100);
  const go = (n: S) => navigate(`/tasks/t1?s=${n}`, { replace: true });
  const cancelled = s === 'cancelled';
  const at = cancelled ? 2 : ORDER.indexOf(s);
  const delivered = at >= 3;
  const scrollEnd = query.get('scroll') === 'end';
  useEffect(() => {
    if (!scrollEnd) return;
    const toEnd = () => document.querySelectorAll('.sg-taskpage__scroll').forEach((el) => { el.scrollTop = el.scrollHeight; });
    const timers = [50, 400, 1200].map((ms) => window.setTimeout(toEnd, ms));
    return () => timers.forEach((t) => window.clearTimeout(t));
  }, [s, scrollEnd]);
  return (
    <div className="sg-taskpage sg-storetask">
      <div className="sg-taskpage__header">
          <TaskHeaderBar
            title="吸奶器主图合规审核"
            status={delivered ? 'review' : 'running'}
            statusTag={cancelled ? { label: '已取消 · 交付 2 张', tone: 'neutral', size: 22 } : delivered ? { label: s === 'appealed' ? '申诉中' : '已交付 · 可申诉', tone: 'warning', size: 22 } : { label: at === 0 ? '等你确认' : at === 1 ? '等你补充' : '进行中', tone: at <= 1 ? 'warning' : 'info', size: 22 }}
            workspaceTag={{ label: '北美上新 Q1', tone: 'neutral', size: 22, icon: 'folder' }}
            members={[lead, avatarOf('李琳')]}
            actions={['orchestrate']}
            railToggle={{ label: '进度与成果', onClick: () => setRailOpen(true) }}
          />
      </div>
      <div className="sg-storetask__row">
      <div className="sg-taskpage__main">
        <div className="sg-taskpage__scroll">
          <div className="sg-taskpage__column">
            <MessageItem role="user" author="李琳" avatar={avatarOf('李琳')} time="今天 10:31" body="帮我审核这 5 张吸奶器主图和场景图，看看能不能上 Amazon 北美站。" attachments={IMGS} />
            <MessageItem role="expert" author={LEAD} avatar={lead} time="10:31" leadTag subtitle="内容与合规" body="工作流「工业级内容审核」可以逐张给出审核报告，按结果扣 credits。下面是报价，确认后开始。">
              <div style={{ marginTop: 10 }}><QuoteCard s={s} onUse={() => go('input')} tipOpen={query.get('tip') === '1'} /></div>
            </MessageItem>
            {at >= 1 && (
              <MessageItem role="expert" author={LEAD} avatar={lead} time="10:32" leadTag subtitle="内容与合规" body="开始前需要你补充品类，规则库按品类挑适用的规则。">
                <div style={{ marginTop: 10 }}><InputCard s={s} onSubmit={() => go('running')} /></div>
              </MessageItem>
            )}
            {s === 'running' && <InlineNotice icon="loader" tone="muted" text="正在审核第 3/5 张 · 大约 1 分钟一张，审完会通知你" action="取消运行" onAction={() => go('cancelled')} />}
            {cancelled && (
              <MessageItem role="expert" author={LEAD} avatar={lead} time="10:35" leadTag subtitle="内容与合规" body="已按你的要求停止审核。审完的 2 张（主图-01、主图-02）照常交付报告，按合格计费；没审的 3 张不计费，预留的 credits 已退回。本次是首次免费试用，实际不扣 credits。" />
            )}
            {delivered && (
              <MessageItem role="expert" author={LEAD} avatar={lead} time="10:42" leadTag subtitle="内容与合规" body="5 张图审核完了：主图-01 有 2 处不符合，场景-03 有 1 处无法判断；细节-05 图片过暗无法审核，不计费；其余符合。">
                <div style={{ display: 'flex', flexDirection: 'column', gap: 10, marginTop: 10 }}>
                  <ReportCard cur={cur} setCur={setCur} />
                  <SettleCard s={s} onAppeal={() => go('appeal')} />
                </div>
              </MessageItem>
            )}
          </div>
        </div>
        <div className="sg-taskpage__composer">
          <Composer placeholder={`回复${LEAD}，或补充要求…`} tools={['materials', 'experts', 'skills']} canSend={false} width={720} />
          <ComposerContextBar lead={LEAD} model="自动" />
        </div>
      </div>
      <div className={`sg-taskpage__sidewrap${railOpen ? ' is-open' : ''}`} inert={narrow && !railOpen}>
        <TaskSidePanel
          tab={tab}
          onTab={setTab}
          steps={stepsFor(s)}
          {...(delivered ? { statusNote: s === 'appealed' ? '申诉中，等待判定' : '已交付，3 天内可申诉' } : {})}
          artifacts={delivered ? [{ id: 'a1', title: '内容审核汇总表', kind: 'document', current_version: { number: 1, state: 'final', created_at: null }, updated_at: null }] : []}
          materials={[]}
          participants={[{ id: 'p1', kind: 'expert', role: 'lead', state: '', expert: { id: 'e1', name: LEAD, avatar_ref: null }, user: null } as never]}
          counts={{ artifacts: delivered ? 1 : 0, materials: 5 }}
          onOpenArtifact={() => undefined}
        />
      </div>
      </div>
      {railOpen && <div className="sg-railbackdrop" onClick={() => setRailOpen(false)} />}
      {s === 'appeal' && <AppealDialog onClose={() => go('delivered')} onSubmit={() => go('appealed')} />}
    </div>
  );
}
