# Sage Store 设计参考 / Design reference

这里是 Sage Store 网页与 App 的可运行设计稿，对应 Figma 文件 `hlkJlWYpqeTkafxbzq5xHX`（节点映射见 `figma/figmap.json`）。不是生产代码：页面数据都是写死的示例，按钮不连任何服务。

Runnable design prototypes for the Sage Store web pages and App screens. Not production code: all data is hard-coded sample data.

## 网页 / Web (`web/`)

- `pages/`：Store 页面（store-*.html）与账户区页面（account-*.html），中英各 33 页。`billing.css`、`content-pages.css`、`site-shell.js`、`redesign.css`、`experience.css`、`icons/` 复制自 Sage-2.0 官网（feat/billing-accounts aecc23c），只为让设计稿独立打开；指向官网其他页面的链接在这里打不开。
- `gen/`：页面生成器。`gen_store.py`、`gen_store_en.py` 生成 Store 页，`gen_console.py` 生成 MP04/MP05/MP10 与账户区页。改设计时改生成器再重生成，不手改页面：

  ```sh
  cd design/web/gen && python3 gen_store.py && python3 gen_store_en.py && python3 gen_console.py
  ```

  设 `STORE_OUT=<目录>` 可输出到别处。
- 预览：`cd design/web && python3 -m http.server 8765 --bind 127.0.0.1`，打开 http://127.0.0.1:8765/pages/store.html 。
- 版面检查（孤字、截断、溢出）：`PLAYWRIGHT_MODULE=<playwright 路径> node qa/qa.cjs "$(cat qa/qa_web_args.json)"`，132 项；加 `NATURAL=1` 再跑一遍。

真实账户区的入口（API Key、运行记录、待验收与申诉、用量页签）在 Sage-2.0 仓开发，Store 服务接入前显示"尚未接入"空态。

## App (`app/`)

- `overlay/`：在 Sage-2.0 `app/`（aecc23c）基础上改动或新增的文件：v1.6 定稿屏（`screens/v016-*`、`features/v016`、`features/unified`）、Store 屏（`screens/store-market`、`screens/store-task`、`features/store`）、共享组件样式调整和示例数据 `src/mock.ts`。未收录方案 A/B 与规范可视化探索稿，`routes.ts` 里它们的路由打不开。
- 还原与预览：

  ```sh
  design/app/apply.sh <Sage-2.0 克隆路径> <目标目录>
  cd <目标目录> && npm ci && npx vite --host 127.0.0.1 --port 5199
  ```

- 版面检查：`qa/` 下三组参数（48、12、4 项），用法同网页。
- 字体 Manrope、Noto Sans SC 为 SIL Open Font License。
