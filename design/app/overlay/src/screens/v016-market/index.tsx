import type { ScreenProps } from '../../app/router';
import { ExtDrawer, MARKET_PLUGINS, VendorDrawer } from '../../features/unified/ext';
import { V016Market, viewState } from '../../features/v016/V016';
import { VENDOR_WORKFLOWS } from '../../features/v016/markup';
import '../../features/extensions/board.css';
import '../../features/store/store.css';

/** 扩展管理 › 市场 view (?kind=plugin for 插件); /v016/market/:wfId opens the market workflow or plugin detail drawer over it. */
export default function Screen({ params, query, navigate }: ScreenProps) {
  const kind = query.get('kind') === 'plugin' ? 'plugin' : 'workflow';
  const base = kind === 'plugin' ? '/v016/market?kind=plugin' : '/v016/market';
  const v = params.wfId ? VENDOR_WORKFLOWS.find((x) => x.id === params.wfId) : undefined;
  const p = params.wfId ? MARKET_PLUGINS.find((x) => x.id === params.wfId) : undefined;
  if (!v && !p) return <V016Market kind={kind} navigate={navigate} />;
  const close = () => navigate(base);
  return (
    <div className="sg-dpage has-rail sg-store--drawer" style={{ gridTemplateColumns: 'minmax(0, 1fr) 400px', height: '100%' }}>
      <div className="sg-store__backdrop" onClick={close} />
      <div className="sg-dpage__col" style={{ height: '100%' }}>
        <V016Market kind={p ? 'plugin' : 'workflow'} selected={(v ?? p)!.id} navigate={navigate} />
      </div>
      {v ? <VendorDrawer v={v} onClose={close} onUse={() => navigate('/tasks/t1?s=quote')} /> : <ExtDrawer it={p!} onClose={close} busy={viewState() === 'busy'} {...(viewState() === 'fail' ? { error: '安装失败，请重试' } : {})} />}
    </div>
  );
}
