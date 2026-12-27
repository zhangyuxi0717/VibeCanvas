## 3e8c16b 2026-12-27 11:44:24 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-27 11:44:24 +0800
- 提交：docs(contest): 补充演示视频 Release 附件文件名说明

docs(contest): 补充演示视频 Release 附件文件名说明

Co-Authored-By: Claude Code <noreply@anthropic.com>


 参赛提交材料/00_提交说明.md      | 2 +-
 参赛提交材料/04_演示视频/说明.md | 1 +
 2 files changed, 2 insertions(+), 1 deletion(-)

## 5ae0d28 2026-12-27 11:35:42 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-27 11:35:42 +0800
- 提交：docs(contest): 添加参赛提交材料

docs(contest): 添加参赛提交材料

添加参赛提交说明、Git 提交日志、AI 对话快照、复现指南与技术文档；
按提交要求不随材料提交内部核对清单及其引用；
演示视频超过 GitHub 单文件 100 MB 限制，改由 v1.0.0 Release 附件发布。

Co-Authored-By: Claude Code <noreply@anthropic.com>


 参赛提交材料/00_提交说明.md                        |   80 ++
 参赛提交材料/01_GitHub提交日志/Git提交日志-完整.md |  303 +++++
 参赛提交材料/01_GitHub提交日志/仓库与提交状态.md   |   14 +
 参赛提交材料/01_GitHub提交日志/提交历史-概览.txt   |   17 +
 .../01_Supabase配置对话-2026-11-12.txt             |  980 ++++++++++++++++
 .../02_AI对话快照/02_Supabase配置过程整理.md       |  189 +++
 .../02_AI对话快照/AI完整对话-2026-11-15.txt        | 1213 ++++++++++++++++++++
 参赛提交材料/02_AI对话快照/对话截图1.png           |  Bin 0 -> 118285 bytes
 参赛提交材料/02_AI对话快照/对话截图2.png           |  Bin 0 -> 103040 bytes
 参赛提交材料/02_AI对话快照/对话截图3.png           |  Bin 0 -> 101196 bytes
 参赛提交材料/02_AI对话快照/说明.md                 |   34 +
 参赛提交材料/03_复现指南/复现指南.md               |  193 ++++
 参赛提交材料/04_演示视频/说明.md                   |   21 +
 参赛提交材料/05_技术文档/BILLING.md                |  288 +++++
 参赛提交材料/05_技术文档/DATA-FLOW.md              |  141 +++
 参赛提交材料/05_技术文档/DEMO-VIDEO-JIMENG.md      |  185 +++
 参赛提交材料/05_技术文档/DEMO-VIDEO-NARRATION.md   |  155 +++
 参赛提交材料/05_技术文档/DEPLOY.md                 |  284 +++++
 参赛提交材料/05_技术文档/SUPABASE-SETUP-LOG.md     |  189 +++
 参赛提交材料/05_技术文档/TRIAL.md                  |  196 ++++
 参赛提交材料/05_技术文档/VibeCanvas-README.md      |  189 +++
 参赛提交材料/05_技术文档/evaluation-samples.md     |   24 +
 参赛提交材料/05_技术文档/terminal-desktop.png      |  Bin 0 -> 510580 bytes
 参赛提交材料/05_技术文档/terminal-mobile.png       |  Bin 0 -> 548256 bytes
 参赛提交材料/05_技术文档/作品介绍文档-张瑜唏.pdf   |  Bin 0 -> 845732 bytes
 参赛提交材料/05_技术文档/说明.md                   |   16 +
 26 files changed, 4711 insertions(+)

## 9178035 2026-12-23 23:27:01 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 23:27:01 +0800
- 提交：chore(repo): 移除路演 PPT 文件

chore(repo): 移除路演 PPT 文件

Co-Authored-By: Claude Code <noreply@anthropic.com>


 演示ppt/VibeCanvas-演示ppt-张瑜唏.pptx | Bin 653280 -> 0 bytes
 1 file changed, 0 insertions(+), 0 deletions(-)

## b76e56c 2026-12-23 17:06:49 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:49 +0800
- 提交：chore(repo): 移除内部提交核对清单

chore(repo): 移除内部提交核对清单

Co-Authored-By: Claude Code <noreply@anthropic.com>


 .../提交核对与待补事项.md                          | 25 ----------------------
 1 file changed, 25 deletions(-)

## e89b58e 2026-12-23 17:06:49 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:49 +0800
- 提交：docs(readme): 补充 Next.js 终端启动说明

docs(readme): 补充 Next.js 终端启动说明

Co-Authored-By: Claude Code <noreply@anthropic.com>


 README.md | 21 +++++++++++++++++++++
 1 file changed, 21 insertions(+)

## 3be1b35 2026-12-23 17:06:49 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:49 +0800
- 提交：docs(deck): 添加答辩演示文稿生成脚本

docs(deck): 添加答辩演示文稿生成脚本

Co-Authored-By: Claude Code <noreply@anthropic.com>


 deck/README.md                           |   50 ++
 deck/build.py                            |   71 ++
 deck/diagrams.py                         |  272 ++++++++
 deck/evidence/2026-10-30-measurements.md |   71 ++
 deck/slides.py                           | 1104 ++++++++++++++++++++++++++++++
 deck/theme.py                            |  320 +++++++++
 6 files changed, 1888 insertions(+)

## 1307803 2026-12-23 17:06:49 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:49 +0800
- 提交：docs(supabase): 添加 Supabase 配置记录与脱敏对话

docs(supabase): 添加 Supabase 配置记录与脱敏对话

Co-Authored-By: Claude Code <noreply@anthropic.com>


 docs/SUPABASE-CHAT-2026-11-12.txt | 980 ++++++++++++++++++++++++++++++++++++++
 docs/SUPABASE-SETUP-LOG.md        | 189 ++++++++
 2 files changed, 1169 insertions(+)

## f9ef9be 2026-12-23 17:06:44 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:44 +0800
- 提交：fix(works): 允许保存 neon 配色并修正配色按钮样式

fix(works): 允许保存 neon 配色并修正配色按钮样式

Co-Authored-By: Claude Code <noreply@anthropic.com>


 VibeCanvas.html           | 2 +-
 scripts/check-palette.cjs | 3 +++
 work-library.js           | 2 +-
 work-library.test.js      | 1 +
 4 files changed, 6 insertions(+), 2 deletions(-)

## cb39fc6 2026-12-23 17:06:44 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:44 +0800
- 提交：fix(cloud): 修正云端图片签名地址的 storage 前缀

fix(cloud): 修正云端图片签名地址的 storage 前缀

Co-Authored-By: Claude Code <noreply@anthropic.com>


 cloud-store.js      | 2 +-
 cloud-store.test.js | 2 ++
 2 files changed, 3 insertions(+), 1 deletion(-)

## 8144c55 2026-12-23 17:06:44 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:06:44 +0800
- 提交：chore(build): 接入 Next.js 构建脚本与依赖

chore(build): 接入 Next.js 构建脚本与依赖

Co-Authored-By: Claude Code <noreply@anthropic.com>


 .gitignore         |   8 +
 package-lock.json  | 448 +++++++++++++++++++++++++++++++++++++++++++++++++++--
 package.json       |  12 +-
 tailwind.config.js |   2 +-
 4 files changed, 455 insertions(+), 15 deletions(-)

## 025e167 2026-12-23 17:01:43 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-12-23 17:01:43 +0800
- 提交：feat(ui): 新增 Next.js 霓虹终端前端

feat(ui): 新增 Next.js 霓虹终端前端

Co-Authored-By: Claude Code <noreply@anthropic.com>


 app/globals.css            |  185 ++++++
 app/layout.jsx             |    1 +
 app/page.jsx               |    1 +
 components/Terminal.jsx    | 1533 ++++++++++++++++++++++++++++++++++++++++++++
 components/Workspace.jsx   |    2 +
 next.config.mjs            |    1 +
 postcss.config.js          |    1 +
 scripts/check-terminal.cjs |    3 +
 scripts/start-api.js       |    1 +
 9 files changed, 1728 insertions(+)

## f8c7f3c 2026-11-05 16:22:30 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-05 16:22:30 +0800
- 提交：feat(ui): 打造霓虹赛博朋克创作界面

feat(ui): 打造霓虹赛博朋克创作界面

 VibeCanvas.html | 100 +++++++++++++++++++++++++++++++++++++++++++++++---------
 1 file changed, 85 insertions(+), 15 deletions(-)

## 1fa548b 2026-11-04 16:03:54 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 16:03:54 +0800
- 提交：docs(contest): 添加作品介绍与演示文稿

docs(contest): 添加作品介绍与演示文稿

 作品介绍文档-张瑜唏.docx               | Bin 0 -> 1746323 bytes
 演示ppt/VibeCanvas-演示ppt-张瑜唏.pptx | Bin 0 -> 653280 bytes
 2 files changed, 0 insertions(+), 0 deletions(-)

## b04e0f9 2026-11-04 16:02:07 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 16:02:07 +0800
- 提交：docs(video): 更新测试结果为 111 项

docs(video): 更新测试结果为 111 项

 docs/DEMO-VIDEO-NARRATION.md | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)

## bbfd221 2026-11-04 16:02:06 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 16:02:06 +0800
- 提交：feat(image): 提供 SDXL ComfyUI API 工作流

feat(image): 提供 SDXL ComfyUI API 工作流

 comfyui-workflow.json | 86 +++++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 86 insertions(+)

## 5031dc8 2026-11-04 16:02:06 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 16:02:06 +0800
- 提交：fix(security): 区分开发与生产内容安全策略

fix(security): 区分开发与生产内容安全策略

 http-security.js      | 17 ++++++++++++++---
 http-security.test.js | 22 ++++++++++++++++++++++
 package.json          |  4 ++--
 3 files changed, 38 insertions(+), 5 deletions(-)

## f512cfc 2026-11-04 16:02:06 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 16:02:06 +0800
- 提交：fix(generate): 规范化模型文案与多页类型

fix(generate): 规范化模型文案与多页类型

 server.js      | 27 +++++++++++++++++++--------
 server.test.js | 13 +++++++++++++
 2 files changed, 32 insertions(+), 8 deletions(-)

## f8534ce 2026-11-04 11:48:48 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-11-04 11:48:48 +0800
- 提交：docs(submission): 补充复现指南与技术文档

docs(submission): 补充复现指南与技术文档

 README.md                                          |  23 +++++++++++++++----
 .../技术文档-VibeCanvas-张瑜唏.pdf                 | Bin 0 -> 1327666 bytes
 .../提交核对与待补事项.md                          |  25 +++++++++++++++++++++
 3 files changed, 44 insertions(+), 4 deletions(-)

## d4eeb21 2026-10-31 01:18:51 +0800

- 作者：zhangyuxi0717 <2218241912@qq.com>
- 时间：2026-10-31 01:18:51 +0800
- 提交：chore(repo): 建立参赛项目真实提交基线

chore(repo): 建立参赛项目真实提交基线

 .env.development.example                           |   28 +
 .env.example                                       |  130 +
 .env.production.example                            |   89 +
 .env.test.example                                  |   35 +
 .gitignore                                         |   25 +
 README.md                                          |  153 +
 VibeCanvas.html                                    | 1832 ++++++++++
 billing.test.js                                    |  700 ++++
 billing/accounts.js                                |   93 +
 billing/audit.js                                   |   49 +
 billing/ledger.js                                  |  338 ++
 billing/orders.js                                  |  174 +
 billing/providers/alipay.js                        |  249 ++
 billing/providers/mock.js                          |  136 +
 billing/service.js                                 |  577 ++++
 cloud-backup.js                                    |   92 +
 cloud-backup.test.js                               |  148 +
 cloud-store.js                                     |   51 +
 cloud-store.test.js                                |   12 +
 comfyui-service.js                                 |   19 +
 comfyui-service.test.js                            |    4 +
 config.js                                          |  223 ++
 config.test.js                                     |  115 +
 deploy/Caddyfile                                   |   23 +
 deploy/vibecanvas.service                          |   30 +
 diagnose-model.js                                  |   21 +
 diagnose.js                                        |   15 +
 docs/BILLING.md                                    |  288 ++
 docs/DATA-FLOW.md                                  |  141 +
 docs/DEMO-VIDEO-JIMENG.md                          |  185 +
 docs/DEMO-VIDEO-NARRATION.md                       |  155 +
 docs/DEPLOY.md                                     |  284 ++
 docs/TRIAL.md                                      |  196 ++
 docs/evaluation-samples.md                         |   24 +
 .../plans/2026-10-29-carousel-export.md            |   21 +
 docs/superpowers/plans/2026-10-30-cloud-works.md   |   15 +
 .../plans/2026-10-31-vibecanvas-参赛完善.md        |  101 +
 .../specs/2026-10-31-vibecanvas-参赛完善-design.md |   70 +
 favicon.svg                                        |    4 +
 http-security.js                                   |  133 +
 image-prompts.js                                   |   73 +
 image-prompts.test.js                              |   76 +
 image-service.js                                   |   52 +
 image-service.test.js                              |   13 +
 package-lock.json                                  | 3558 ++++++++++++++++++++
 package.json                                       |   37 +
 scripts/backup-cloud.js                            |   36 +
 scripts/backup-data.sh                             |   32 +
 scripts/build.mjs                                  |  160 +
 scripts/check-config.js                            |   53 +
 scripts/e2e.mjs                                    |  181 +
 scripts/resilience.mjs                             |  162 +
 scripts/restore-cloud.js                           |   53 +
 scripts/restore-data.sh                            |   36 +
 scripts/start-trial.mjs                            |  116 +
 server.js                                          |  468 +++
 server.test.js                                     |   33 +
 supabase/migrations/001_cloud_works.sql            |   28 +
 tailwind.config.js                                 |    8 +
 telemetry.js                                       |  106 +
 trial-guard.test.js                                |  183 +
 work-library-browser-test.html                     |    5 +
 work-library.js                                    |   34 +
 work-library.test.js                               |   10 +
 64 files changed, 12491 insertions(+)
