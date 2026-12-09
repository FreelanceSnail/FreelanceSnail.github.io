# 0001：主站切换为 SolarPunkAI，蜗牛咖啡馆收拢为可拆分子区

```yaml
status: accepted
note: 视觉风格统一性、主区顶栏入口与 `_solarpunk/` 文档形态已由 ADR-0002 更新
```

我们将本站主身份从「蜗牛咖啡馆」切换为 **SolarPunkAI**，以 Jekyll 原生构建同时承载 SolarPunkAI 主区（`/` 与 `_solarpunk/` 方案文档）与 **蜗牛咖啡馆** 子区（`/snail-cafe/*` 与 `_posts/` 咖啡馆日志），全站统一采用“阳光工坊”暖米纸与森林绿视觉体系，但两区的导航上下文和内容目录物理隔离。当前 `CNAME` 暂维持 `snail-cafe.cn` 直到其到期并申请新的 `solarpunk` 域名，届时蜗牛咖啡馆将独立迁出至子域名，因此现在提前按 `/snail-cafe/` 命名空间和 `_posts/` 目录划清拆分边界。

## 关键取舍与反直觉约束

- **明确排除已废弃的 `SolarPunkAI Box`**：尽管关联仓库 `solarpunk-ai` 曾围绕 `SolarPunkAI Box` 编写文档，但 Box 发行版计划已废弃；本站首页与方案文档只聚焦 SolarPunkAI 理念与可替换的通用工程方案，不宣传或链接 Box 仓库。
- **量化实验室整体退役（取代原「保留 `/lab/*.json` 根路径兼容」）**：2026-12-08 维护者决定废弃整个 **量化实验室**，`/dashboard/*` 与 `/snail-cafe/lab/*` 页面、`lab/*.json`、`lab/*.css`、`lab/tools/momentum_rotation.py` 一并删除，不再提供根路径数据兼容；旧地址由统一 404 承接，不得再为它们新增跳转或导出任务。
- **删除旧辅助页面**：Google OAuth 公开页（`/apps/dot-snapshot/*`）与 `lab/eggy-math/` 一并移除；原根路径仅 `/blog/`、`/about/` 保留轻量跳转页指向 `/snail-cafe/*`。
- **文章采用 Jekyll Collections 物理分流**：使用 `_solarpunk/` 存放常青的 **方案文档**，`_posts/` 专放时间序 **咖啡馆日志**，替代单目录按 `categories` 过滤，以降低未来拆分蜗牛咖啡馆子域名仓库时的剥离成本。
