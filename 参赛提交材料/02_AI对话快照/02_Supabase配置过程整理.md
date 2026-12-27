# Supabase 配置聊天记录

> 本文记录 2026-11-12 配置 VibeCanvas 云端存储（Supabase）的完整过程，包括关键对话、操作命令、踩坑与最终验证结果。
> 所有密钥均已打码，真实值只存在于本地 `.env`（已被 `.gitignore` 忽略），请勿把 `.env` 提交到仓库或发给他人。

---

## 一、目标

让 VibeCanvas 支持：

1. 邮箱魔法链接登录（Supabase Auth）；
2. 作品云端同步（`cloud_works` 表）；
3. 作品配图上传到私有 Storage bucket，并通过签名 URL 访问；
4. 试用期仅限受邀邮箱使用。

---

## 二、最终项目信息

| 项目 | 值 |
|---|---|
| Supabase 项目名 | vibecanvas |
| Project Ref | `gslzswebtjmlpvilhufz` |
| 区域 | ap-south-1 |
| API URL | `https://gslzswebtjmlpvilhufz.supabase.co` |
| Storage Bucket | `vibecanvas-private`（私有） |
| 数据表 | `cloud_works`（RLS：仅本人可读写） |
| 登录账号 | 2218241912@qq.com |
| 试用名单 | `TRIAL_ALLOWED_EMAILS=2218241912@qq.com`，`TRIAL_MAX_USERS=10` |

---

## 三、关键聊天记录

### 1. 检查是否已有 Supabase 项目

**我：** 帮我查看现在已经有 Supabase 项目了吗

**回复要点：** 仓库里只有 `supabase/migrations/001_cloud_works.sql` 和 `.env` 占位符，没有真实项目，需要新建。

### 2. 需要配置清单

**我：** 需要

**回复要点：** 给出一份完整清单：建项目 → 执行迁移 → 建私有 bucket → 取 URL/anon/service_role key → 写入 `.env` → 设置登录回调 → 重启并验证。

### 3. 开始执行

**我：** 你帮我按照步骤运行一下

**选择方案：** 「你建项目，我做其余（推荐）」—— 用户在 Supabase 控制台创建项目，我负责其余步骤。

### 4. CLI 登录踩坑

**我：** 我已经打开了，你自己查询一下对应密钥

- `npx supabase` 报 `AccessTokenRequiredError`，需要 `sbp_` 开头的 Personal Access Token。
- `npx supabase login --no-browser` 报 `LoginMissingTokenError: Cannot use automatic login flow inside non-TTY environments.`

**我：** 我的 access token 是 `****（已打码）`

**回复要点：** 格式不对（应为 `sbp_0102...`），而且看起来像密码，建议尽快修改。

**我：** `sbp_****（已打码）`

**回复要点：** 中间被打码了，无法使用；请提供完整 token，或用文件/环境变量方式传入。

**我：** 登陆好了 0261b63f

**回复要点：** `0261b63f` 是浏览器端登录验证码，不是 access token；需要把它粘贴到终端里 `supabase login` 的提示处。

**我：** 好了

最终通过 CLI 交互式登录成功。

### 5. 写入配置并验证

**我：** 2218241912@qq.com

**回复要点：** 已写入 `.env`，包含：

```dotenv
SUPABASE_URL=https://gslzswebtjmlpvilhufz.supabase.co
SUPABASE_ANON_KEY=eyJ...（已打码）
SUPABASE_SERVICE_ROLE_KEY=eyJ...（已打码）
SUPABASE_STORAGE_BUCKET=vibecanvas-private
CLOUD_REQUIRED=false
TRIAL_ALLOWED_EMAILS=2218241912@qq.com
TRIAL_MAX_USERS=10
```

随后执行迁移、创建私有 bucket，并重启服务。

### 6. 前端更新后的问题

**我：** 我的前端已经更新了

截图显示：已登录 2218241912@qq.com，云端作品 1 个，当前作品已关联，但红色报错「作品数据损坏。」

**原因：** `work-library.js` 的校验器只允许 `matcha/lavender/peach/sky`，而新版终端新作品默认 `paletteId:'neon'`，导致本地保存时校验失败。

**修复：** [work-library.js](../work-library.js) 第 7 行加入 `neon`，并在 [work-library.test.js](../work-library.test.js) 增加回归测试（遍历全部 5 个调色板）。

### 7. 云端图片打不开

**原因：** Supabase 签名接口返回的是 `/object/sign/...`，不带 `/storage/v1` 前缀，原代码拼出的 URL 少了这一段，导致 404。

**修复：** [cloud-store.js](../cloud-store.js) 的 `signedAssetUrl` 兼容三种返回形式（`/object/sign/...`、`/storage/v1/object/sign/...`、绝对 URL），并新增测试用例。用真实 Supabase 做过上传 → 签名 → 下载 → 删除的闭环验证。

### 8. 配图服务不可用

**我：** 配图服务有问题

**两个根因：**

1. `.env` 中 `COMFYUI_WORKFLOW_PATH` 指向不存在的 `C:\Users\Lenovo\Desktop\SaaS\comfyui-workflow.json`，每次请求 0ms 就抛 ENOENT；
2. ComfyUI 本体没有启动，8188 端口无人监听。

**修复：**

```dotenv
COMFYUI_WORKFLOW_PATH=C:/Users/Lenovo/Desktop/张瑜唏VibeCanvas/comfyui-workflow.json
```

并启动 ComfyUI：

```bash
cd E:/imagesLLM/ComfyUI-portable/ComfyUI_windows_portable
./python_embeded/python.exe -s ComfyUI/main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch
```

重启 3006 API 后验证：SDXL 单张约 20 秒，`/api/image-tasks` 全链路返回 1.2 MB PNG。

---

## 四、验证结果

| 检查项 | 结果 |
|---|---|
| `GET /healthz` | `{"status":"ok"}` |
| `GET /readyz` | `database.ok: true` |
| `GET /api/auth/config` | `configured: true` |
| Supabase Auth 用户 | 已创建（2218241912@qq.com） |
| `cloud_works` 记录 | 2 条 |
| Storage 上传/签名/下载 | 通过（200, image/png） |
| 单元测试 | work-library 9/9，cloud-store 4/4 |
| 配图生成 | ComfyUI 20 秒出图，链路通过 |
| 文案生成 | 纯文字多页 200；单页 + 照片 200 |

---

## 五、日常启动方式

```bash
# 1. API（读取 .env，端口 3006）
npm run start:api

# 2. 前端（端口 3010，/api 代理到 3006）
npm run start:terminal

# 3. ComfyUI（配图需要）
cd E:/imagesLLM/ComfyUI-portable/ComfyUI_windows_portable
./python_embeded/python.exe -s ComfyUI/main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch
```

打开 http://localhost:3010 即可使用。

---

## 六、注意事项

- **密钥安全：** `SUPABASE_SERVICE_ROLE_KEY` 是全权限密钥，只能放在服务端 `.env`，绝不能进前端代码或提交仓库。
- **登录限流：** Supabase 内置 SMTP 每小时约 2 封邮件，频繁重发登录链接会被限流；正式使用建议配置自定义 SMTP。
- **配图限流：** 每 IP 每分钟 5 次，单用户每日 90 次，全局每日 200 次。
- **`.env` 不随仓库走：** 换机器部署时需要重新填写所有变量。
- **视觉模型：** 当前 `VISION_API_URL` 指向 DeepSeek chat 接口，图片输入实际会被忽略；如需真正读图，需更换支持视觉的模型端点。

---

## 七、原始完整对话

完整逐条 transcript（含工具调用细节）位于：

```
C:\Users\Lenovo\.claude\projects\c--Users-Lenovo-Desktop----VibeCanvas\85d76515-3891-4895-8b34-8eb7f1f93c87.jsonl
```

注意：该文件可能包含当时输入的密钥片段，请勿外传。
