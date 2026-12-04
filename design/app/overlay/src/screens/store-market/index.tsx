import { useState } from 'react';
import type { ScreenProps } from '../../app/router';
import { NotificationBell } from '../../components/NotificationBell/NotificationBell';
import { Tab } from '../../components/Tabs/Tab';
import { TextMenu } from '../../features/experts/parts';
import { SCENES, WORKFLOWS } from '../../features/store/data';
import { AskCard, WorkflowCard, WorkflowDrawer } from '../../features/store/parts';
import { ExtensionsBoard } from '../../features/extensions/ExtensionsBoard';
import { ExtensionsHeader, KindTabs } from '../extensions/header';
import '../../features/extensions/board.css';
import '../../features/store/store.css';

export default function Screen({ params, query, navigate }: ScreenProps) {
  const [q, setQ] = useState('');
  const [scene, setScene] = useState(SCENES[0]!);
  const view = query.get('view') ?? 'workflows';
  const kind = query.get('kind') ?? '';
  const open = params.wfId ? WORKFLOWS.find((w) => w.id === params.wfId) : undefined;
  const body = (
    <>
      <ExtensionsHeader navigate={navigate} tab="market" installedCount={12} q={q} onSearch={setQ} description="工作流不用安装，在任务里按结果付费；扩展安装后给专家长期用" />
      <div className="sg-tabs sg-xkinds" role="tablist" aria-label="市场内容">
        <Tab size={37} label="工作流" selected={view === 'workflows'} onSelect={() => navigate('/extensions/store', { replace: true })} />
        <Tab size={37} label="扩展" selected={view === 'extensions'} onSelect={() => navigate('/extensions/store?view=extensions', { replace: true })} />
      </div>
      {view === 'workflows' ? (
        <>
          <div className="sg-store__filters">
            <TextMenu prefix="场景：" value={scene} options={SCENES.map((s) => ({ value: s, label: s }))} onChange={setScene} />
            <TextMenu prefix="来源：" value="all" options={[{ value: 'all', label: '全部工作台' }]} onChange={() => undefined} />
            <TextMenu prefix="计价：" value="all" options={[{ value: 'all', label: '全部' }]} onChange={() => undefined} />
            <TextMenu prefix="状态：" value="all" options={[{ value: 'all', label: '全部' }]} onChange={() => undefined} />
            <span className="sg-store__filters-end">{`共 ${WORKFLOWS.length} 条 · 交付合格才扣 credits`}</span>
          </div>
          <div className="sg-xgrid">
            {WORKFLOWS.map((w) => (
              <WorkflowCard key={w.id} w={w} selected={open?.id === w.id} onOpen={() => navigate(`/extensions/store/${w.id}`, { replace: true })} />
            ))}
<AskCard />
          </div>
        </>
      ) : (
        <>
          <KindTabs kind={kind} onChange={(k) => navigate(k ? `/extensions/store?view=extensions&kind=${k}` : '/extensions/store?view=extensions', { replace: true })} />
          <ExtensionsBoard tab="market" kind={kind} q={q.trim()} />
        </>
      )}
    </>
  );
  if (!open)
    return (
      <div className="sg-dpage">
        <div className="sg-dpage__top"><NotificationBell onClick={() => navigate('/notifications')} /></div>
        <div className="sg-dpage__body">{body}</div>
      </div>
    );
  return (
    <div className="sg-dpage has-rail sg-store--drawer" style={{ gridTemplateColumns: 'minmax(0, 1fr) 400px' }}>
      <div className="sg-store__backdrop" onClick={() => navigate('/extensions/store')} />
      <div className="sg-dpage__col">
        <div className="sg-dpage__top" />
        <div className="sg-dpage__body">{body}</div>
      </div>
      <WorkflowDrawer w={open} onClose={() => navigate('/extensions/store')} navigate={navigate} />
    </div>
  );
}
