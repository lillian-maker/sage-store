import type { IconName } from '../../components/Icon/Icon';
import type { TagTone } from '../../components/Tag/Tag';

/** Design fixtures for the Sage Store screens. Prices are the PRD v0.9 placeholder prices; states are examples. */
/** Customers only see two states: listed (after internal testing and the six launch gates) and in preparation. */
export type WfStatus = 'listed' | 'preparing';
export const STATUS_LABEL: Record<WfStatus, string> = { listed: '已上架', preparing: '筹备中' };
export const STATUS_TONE: Record<WfStatus, TagTone> = { listed: 'success', preparing: 'neutral' };

export interface Workflow {
  id: string;
  name: string;
  icon: IconName;
  oneLiner: string;
  /** Card line: must fit the 2-line card clamp, which Figma renders without an ellipsis. */
  card: string;
  unit: string;
  price: string;
  trial: string;
  source: string;
  scene: string;
  status: WfStatus;
  inputs: string[];
  outputs: string;
  counts: string[];
  free: string[];
  platformKb: string;
  enterpriseKb: string;
  notDo: string;
  eta: string;
  sample: string;
  quality: string;
}

/** Price as shown to users: "10 credits / 图" (unit "每张图" → "图"). */
export const perUnit = (w: Pick<Workflow, 'unit' | 'price'>) => `${w.price} / ${w.unit.replace(/^每张?/, '')}`;

export const WORKFLOWS: Workflow[] = [
  {
    id: 'content-review', name: '工业级内容审核', icon: 'image', status: 'listed',
    oneLiner: '按设计规范和合规规则审核商品图：测安全距离，逐项判断法务合规、措辞、平台规则、设计常识是否符合',
    card: '按设计规范和合规规则逐张审核商品图，交付审核报告',
    unit: '每张图', price: '10 credits', trial: '首次免费 5 张', source: '内容审核工作台', scene: '新市场进入与上架 · 商品上新',
    inputs: ['一组图片，最多 20 张（png / jpg / webp，单张小于 20 MB）', '品类', '审核规范：平台通用规范，或随单上传自己的规范'],
    outputs: '每张图一份审核报告：逐项结论（符合 / 不符合 / 无法判断）、类别、依据、图上标注；一批另附汇总表',
    counts: ['一张图的审核报告算一次'],
    free: ['图片无法读取、格式不支持或超过 20 MB', '这张图所有规则都“无法判断”'],
    platformKb: '内容审核规则库 · 法务合规、措辞、平台规则、设计常识；北美文化规则建设中',
    enterpriseKb: '可选：品牌视觉规范、产品线设计红线；未挂载时按平台通用规范审核',
    notDo: '不修改图片；本期不识别材质；合规结论只依据规则库，不构成法律意见', eta: '单张约 1 分钟；20 张约 20 分钟', sample: '吸奶器主图 1 组（已去品牌）：报告与标注样式', quality: '评测结果 XX%（占位）· 近 30 天运行 XX 次（占位）',
  },
  {
    id: 'storyboard', name: '商品分镜', icon: 'file', status: 'preparing',
    oneLiner: '只给商品资料和卖点，交付一整套商品视频素材：故事板与参考画面、产品六视图、15s 视频',
    card: '只给商品资料和卖点，交付故事板、六视图与 15s 视频',
    unit: '每套', price: '300 credits', trial: '试用只出样例', source: '视频引擎（SV-Agent）', scene: '内容与社媒 · 社媒与广告素材',
    inputs: ['商品图片和资料', '主卖点', '投放平台', '语言'], outputs: '故事板 PDF 与每帧 PNG、产品六视图、15s 视频（MP4，默认 9:16）',
    counts: ['交付一整套素材算一次'], free: ['运行失败或交付物为空'], platformKb: '电商短视频结构库', enterpriseKb: '必填：商品资料与卖点表；可选：品牌调性指南', notDo: '不负责投放', eta: '待实测', sample: '含短视频的整套样例（筹备中）', quality: '上架前公布评测结果',
  },
  {
    id: 'data-collect', name: '外部数据采集', icon: 'globe', status: 'preparing',
    oneLiner: '按你给的来源和条件采集电商平台与社媒的公开数据，交付结构化数据集',
    card: '按你给的来源和条件采集公开数据，交付结构化数据集',
    unit: '每条有效记录', price: '1 credit', trial: '首次免费 20 条', source: '外部数据采集工作台', scene: '新品机会与老品改良 · 证据收集与监测',
    inputs: ['来源平台', '关键词、店铺、商品链接或账号', '时间范围、字段、最多条数'], outputs: '数据集（表格或 JSON），每条带原文出处与采集时间',
    counts: ['去重、关键字段齐全、出处可追溯的一条记录算一次'], free: ['重复或缺关键字段的记录'], platformKb: '采集来源授权台账', enterpriseKb: '无', notDo: '不采集非公开数据', eta: '每次查询最多 20 条，可多次查询', sample: '筹备中', quality: '上架前公布评测结果',
  },
  {
    id: 'ad-diagnosis', name: '广告诊断', icon: 'megaphone', status: 'preparing',
    oneLiner: '读取广告报表，按广告域知识库的诊断方法找出问题，给出调整建议',
    card: '读取广告报表，找出问题并给出调整建议',
    unit: '每份报告', price: '200 credits', trial: '首次免费 1 份', source: 'AD Agent 与广告域知识库', scene: '存量增长与促销 · 广告投放监控与复盘',
    inputs: ['广告报表导出文件（Meta、TikTok）', '店铺和品类、诊断周期、目标'], outputs: '诊断报告：问题清单、依据编号、调整建议、预计影响',
    counts: ['一个广告账户、一个周期的报告算一次'], free: ['报表字段不全被退回'], platformKb: '广告域知识库（ADS）', enterpriseKb: '可选：广告经营口径', notDo: '不直接修改广告后台', eta: '待实测', sample: '筹备中', quality: '上架前公布评测结果',
  },
  {
    id: 'viral-remake', name: '爆款复刻', icon: 'refresh', status: 'preparing',
    oneLiner: '给一条爆款视频链接和自己的商品资料，按原视频结构复刻一条自己商品的投放视频',
    card: '给一条爆款视频和商品资料，按原结构复刻投放视频',
    unit: '每条视频', price: '300 credits', trial: '—', source: '视频引擎（SV-Agent）', scene: '内容与社媒 · 社媒与广告素材',
    inputs: ['参考视频链接', '商品图片和资料', '复刻场景'], outputs: '按参考视频结构、画面全部重做的视频，附故事板',
    counts: ['交付一条视频算一次'], free: ['运行失败'], platformKb: '电商短视频结构库', enterpriseKb: '必填：商品资料', notDo: '不复用原视频画面', eta: '待实测', sample: '筹备中', quality: '上架前公布评测结果',
  },
];

export const SCENES = ['全部场景', '新市场进入与上架', '新品机会与老品改良', '存量增长与促销', '内容与社媒'];
export const PROMPT = '请阅读 https://sage.ai/install/market.md ，按里面的步骤把 Sage Store 接入你自己。';
