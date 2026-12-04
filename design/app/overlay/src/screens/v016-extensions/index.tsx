import type { ScreenProps } from '../../app/router';
import { WORKFLOWS } from '../../features/store/data';
import { WorkflowDrawer } from '../../features/store/parts';
import { ExtDrawer, INSTALLED } from '../../features/unified/ext';
import { V016Extensions, viewState } from '../../features/v016/V016';
import type { ExtKind } from '../../features/v016/markup';
import '../../features/extensions/board.css';
import '../../features/store/store.css';

const KINDS: ExtKind[] = ['workflow', 'plugin', 'skill', 'connector', 'agent'];

/** 扩展管理 (installed App 0.1.16 layout, A01); ?kind= picks the category tab; /v016/extensions/:wfId opens the workflow or extension detail drawer over it. */
export default function Screen({ params, query, navigate }: ScreenProps) {
  const q = query.get('kind') as ExtKind | null;
  const kind: ExtKind = q && KINDS.includes(q) ? q : 'workflow';
  const base = kind === 'workflow' ? '/v016/extensions' : `/v016/extensions?kind=${kind}`;
  const wf = params.wfId ? WORKFLOWS.find((w) => w.id === params.wfId) : undefined;
  const ext = params.wfId ? INSTALLED.find((i) => i.id === params.wfId) : undefined;
  if (!wf && !ext) return <V016Extensions kind={kind} navigate={navigate} />;
  const close = () => navigate(base);
  return (
    <div className="sg-dpage has-rail sg-store--drawer" style={{ gridTemplateColumns: 'minmax(0, 1fr) 400px', height: '100%' }}>
      <div className="sg-store__backdrop" onClick={close} />
      <div className="sg-dpage__col" style={{ height: '100%' }}>
        <V016Extensions kind={ext ? ext.kind : 'workflow'} selected={(wf ?? ext)!.id} navigate={navigate} />
      </div>
      {wf ? (
        <WorkflowDrawer key={query.toString()} w={wf} onClose={close} navigate={navigate} detailsOpen={query.has('open')} copiedOpen={query.has('copied')} />
      ) : (
        <ExtDrawer it={ext!} onClose={close} busy={viewState() === 'busy'} {...(viewState() === 'fail' ? { error: ext!.kind === 'connector' ? '连接授权服务暂时不可用，请稍后再试' : '安装失败，请重试' } : {})} />
      )}
    </div>
  );
}
