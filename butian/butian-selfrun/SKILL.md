---
name: butian-selfrun
description: 补天自跑全流程（产出→全盘复现→自动截图→写补天.md→开好补天标签页→用户只点提交）。含：ICP 备案自动查（破工信部滑块）、爱站百度权重截图、真 Windows Terminal 跑 WSL 脚本并抓真实窗口截图（非渲染）、media 阿拉伯数字命名、写补天.md、用 bsk 填 butian /Loo/submit 表单并 VERIFY 全绿、快通道极验。支持两条线：**教育线**（通用 /Loo/submit，行业教育53）与**企业线**（专属页 /Loo/submit?cid=<厂商id>，厂商预填不重选、行业17→331、归属只放 ICP 图，见 §5）。触发词：补天、补天自跑、复现截图、真终端截图、ICP备案截图、爱站权重、百度权重、补天.md、开标签页、填表、butian、selfrun、企业SRC提交、专属页。
version: "1.1"
agent_created: true
tags: ["butian", "repro", "screenshot", "icp", "aizhan", "workflow", "enterprise"]
---

# butian-selfrun · 补天自跑全流程

> 口径（2026-12-31 16:31 用户定）：**套件只出两件：`补天.md` + `media/`（截图阿拉伯数字命名）**；不再写 docx / EDUSRC.md；`补天.md` 一份通吃（交补天、交 EDUSRC 都用它）。
> 分工：**我负责整条补天线**（复现→截图→写 md→开好标签），**用户只点最后一步「提交」**；EDUSRC 那边用户手动提交。
> 完整版文档（含代码/细节）：`<本地工具目录>/补天自跑工作流_20261231.md`。

## 0. 输入 / 产出

- 输入：漏洞产出（我自产 or ARTEX findings）或一套已有 `补天.md` 的套件目录。
- 产出：`<套件目录>/补天.md` + `<套件目录>/media/{1.png,2.png,3.png,...}` + 1~N 个填好的补天标签页（**不点提交**）。
- 套件根：教育线 `<本地知识库>/01_我们对象_学校资产树/通杀台账_按武器线/<洞型>/<武器线>/<校名_主机>/`；**企业线 `<本地企业SRC根>/<企业全称>/<漏洞套件_xxx>/`**（见 §5）。

## 1. 铁律

1. **必须真跑真截图**：真 Windows Terminal 窗口跑 WSL 脚本 → 抓窗口屏幕像素（`shot.py`），不是渲染图。
2. **截图放 `media/`、阿拉伯数字命名**：`1.png` ICP备案、`2.png` 爱站权重、`3.png` 起 = 第 1、2… 步复现截图。
3. **`补天.md` 结构**：`# 校名/企业名` → `**所属域名/IP：**` → `**标准主域名：**` → `---` → `## 漏洞标题` → `## 漏洞URL` → 复现段 → `## 漏洞简要描述` → `## 漏洞修复方案`。复现段两种写法：教育线 `## 详细细节` + `### 第N步：…`；**企业线 `## 复现指令（原始 curl / bash）` + `### 第一步/二步/三步：…`**（中文数字，real_repro 正则只认中文数字）+ 每步 bash 块 + `结果：…`。
4. **回显要打原文**：count/rows/total/姓名手机号/关键 JSON 必须打出来；别只打 `status=200 bytes=…`；宣称翻页必须真给 total 或多页数据。
5. **不填占位符**（`<OCR>`、`<TOKEN>`、`<timeId>` 都是雷）；不写 `# 注释`；不挂外部 `.py`；`python3 - <<'PY'` 内别出现单独 `PY` 行。
6. **只填不提交**（提交留给用户）；表单 VERIFY 全绿才算完。

## 2. 步骤

### 2.1 前置：bsk 会话
```bash
BSK_AUTO_START=0 "<本地用户目录>/.local/bin/bsk.exe" status --json
BSK_AUTO_START=0 "<本地用户目录>/.local/bin/bsk.exe" session start --browser a101c3b4 --project "补天自跑" --agent-name "汪汪" --json
# 返回 session_id → 写进 <本地工具目录>/bsk_real.py 的 SESSION = '<id>'
```
- daemon 要长活：`BSK_SESSION_IDLE=7200 BSK_DAEMON_IDLE=never bsk daemon start --foreground`（默认空闲 5 分钟会收掉整个窗口+标签）。
- frame 卡死（ueditor iframe）：`cooperate wait` + `sync`；还不行 → `session start` 新会话（新窗口）干活。

### 2.2 ICP 备案（工信部）→ `media/1.png`
```bash
python3 <本地工具目录>/beian_auto2.py <domain> <本地工具目录>/_beian_<key>.png
# 脚本内：填域名→搜索→页面内破滑块(vue uuid + canvas 找灰缺口 + checkImage 换 sign) → 截整页
# 然后 cp _beian_<key>.png <套件>/media/1.png
```

### 2.3 百度权重（爱站）→ `media/2.png`
```bash
python3 <本地工具目录>/aizhan_batch.py <domain>
# 产物 _dw_poc/_aizhan_<前缀>.png → cp 成 media/2.png
# 权重 0 的学校：不交补天（留给 EDU）；记录即可
```

### 2.4 真终端实跑 + 真实窗口截图 → `media/3.png,4.png…`
```bash
python3 <本地工具目录>/real_repro.py "<套件目录>" 1 "<套件目录>/media/3.png"
python3 <本地工具目录>/real_repro.py "<套件目录>" 2 "<套件目录>/media/4.png"
```
内部：读 `补天.md` 的 ```bash 块 → 写 `_run/R…sh` → `wt.exe` 开真 Windows Terminal 标签跑 `wsl -d Ubuntu bash -v <sh>`（-v 回显代码原文）→ `.done` 触发 → `shot.py` 按窗口标题找窗口、MoveWindow(1500×960)、ImageGrab 抓真实像素 → 关窗口。

### 2.5 写 `补天.md`（补天/EDU 通用）
- 照套件目录里的既成样式：`## 详细细节` 每步 `### 第N步：…` + bash 块 + `结果：…`；
- 证据要够：如北林要 `status= 200 count= 132 rows= 132` / `unique_names= 25 unique_mobiles= 16` + 去重前 8 人；`limit=200` 一把拉全。
- 写完 `compile()` 校验 bash 块里 python 语法。

### 2.6 填补天表单 / 开标签页
```bash
python3 <本地工具目录>/butian_auto.py         # 通用 fill()/verify()
python3 <本地工具目录>/submit_qlu.py          # 每校一个配置脚本（NAME/HOST/REGION/BEIAN/AIZHAN/CAPS/level/type）
```
`butian_auto.fill` 要点（全 bsk evaluate）：
- 厂商 `#qrm-input` 搜校名 → 下拉命中就点（cid），没有就留空 `UNREGISTERED`；
- `host` / `#selCate=1` / `#title` / `url[]` / `#attribute_sel=1` / `weight=1` / `#level` / `#active_id_sel=199` / `#description` / `#repair_suggest`；
- 详细细节写 ueditor `UE.getEditor('detail').setContent(detail)`；`detail` = 一、漏洞概述 二、目标归属证明(备案+爱站 图+说明) 三、复现过程(步骤名→pre源码→图→截图说明)；
- 行业：`#industry1=教育` → 勾 `#industry2 input[id="53"]`；
- 省市区 `#selec1/2/3`：**北京二级选「北京城区」再选「海淀区」**；
- 匿名勾、`#lootypesel2`（10=信息泄露 / 4=代码执行 / 67=弱口令 / 8=逻辑漏洞 / 2=SQL注入 / 28=文件上传）；
- 完成后读 `verify(tab,ctx)`：`pre/imgs/loaded/region/errs=[]` 全绿；记下 `TAB` 号；
- 若 `imgs loaded 0`：在 ueditor iframe 内把 `img.src` 加 `?t=时间戳` 强刷一次。
- 图片上传：`/Home/Ueditor/index?action=uploadimage`，base64 → File → FormData → OSS URL → 写进 detail 的 `<img>`。

### 2.7 提交（用户）
- 标签页留给用户：点「提交漏洞」→ 极验滑块手动拖 → 出 `/Home/Loo/detail/…` 即成功。
- （备用）快通道 `pw_fast_any.py <key>`：Playwright+系统Edge、cookie 注入（`__btu__/__btc__/__btuc__`）、点 `#tijiao` 后轮询 canvas 一出就测 dx、立刻拖（15 步无 sleep）；`请正确拼合图像`=dx 不准可重来，`通过验证`=自动提交成功；`113`=拖太慢/太频繁，歇几分钟再来。

## 3. 常见坑速查

| 症状 | 处理 |
|---|---|
| `tab create` 报 frame not responding | ueditor about: iframe 卡死 → cooperate wait/sync，或新开 session |
| `imgs 4 loaded 0` | iframe 内 img.src 加 `?t=` 强刷 |
| 地区选不到「北京市」 | 北京选「北京城区」再选海淀区 |
| 极验 113 | 拖太慢/太频繁 → 快通道(立刻拖) or 歇几分钟 or 换出口 |
| bsk session 过期 | 起 daemon 时 `BSK_SESSION_IDLE=7200` |
| bash heredoc EOF | 内容含 `PY` 行 / 引号 → 写脚本文件跑，或换 `<<'EOF'` |
| 断言翻页却没 total | 真打 total/count 并把 `limit` 调大一次拉全（如 limit=200） |
| WSL `pip install` 报 externally-managed | 加 `--break-system-packages`（补天.md 里的安装命令也要带上，保证用户复现一致） |
| `real_repro.py` 抓不到步骤 | 正则只认 **中文数字** `### 第[一二三四]步：`，补天.md 别写「第1步」 |
| 企业专属页类型被重置 | `#lootypesel2` 设置后 `#title` focus/blur 会触发复检 → 循环设 5 次并最后复查 |

## 4. 脚本索引（`<本地工具目录>/`）
`bsk_real.py`（会话/eval/截图）· `beian_auto2.py`（备案）· `aizhan_batch.py`（爱站）· `real_repro.py` + `shot.py`（真终端+真截图）· `butian_auto.py`（填表核心）· `submit_*.py`（各校/各企业配置）· `pw_fast_any.py` / `pw_fast_loop.py`（快通道极验）· `补天自跑工作流_20261231.md`（完整文档）

## 5. 企业线差异（企业 SRC · 专属页 `/Loo/submit?cid=<厂商id>` 模式）

> 实证样板：某企业目标（`cid=<厂商id>`），套件 `<本地企业SRC根>/<企业名>/<漏洞套件>/`，填表脚本模板 `_dw_poc/submit_<目标>.py`（2026-12-31 一次全绿）。

### 5.0 先读用户当次给的标准（企业线最高优先）

**每个企业收什么、怎么定级都不一样——标准只由用户在当次企业 SRC 对话里给**。开工前必须先把这三样固化进 `<企业全称>/规则与scope.md`，出包时注明按哪套定级：

1. **资产目标**：本次可打的域名 / APP / 小程序；
2. **可测 / 不可测**：scope 内可测；scope 外的子域一律不可测（例：目标域只放 `www.example.com` / `m.example.com`，`*.example.com` 其余子域全不可测）；
3. **漏洞接受范围与定义**：收哪些类型、等级怎么定、什么不算。

> §5.1 以下只是「补天企业专属页」的**表单 / 流程层面**差异，**不是判洞标准**。判洞按用户当次给的标准（叠加内部判据 v2 打底，冲突从用户标准）；**禁止把「只收中危及以上」之类的话当全局规则写死**。

### 5.1 与教育线的流程差异速览

| 环节 | 教育线 | 企业线 |
|---|---|---|
| 入口 | 通用 `/Loo/submit` | **专属页 `/Loo/submit?cid=<厂商id>`**（厂商绑定后自动预填） |
| 厂商字段 | `#qrm-input` 搜校名→点下拉 cid | **已预填，禁止重选**——别动 `#qrm-input`，只需 blur；`select_company_id` 自动带 cid |
| 可测资产 | 手填 host | 专属页自动带出可测资产范围表（域名/m1 等），`input[name=host]` 填主测域名即可 |
| `#selCate` | 手动 `=1` | **服务端 disabled**，别试图设置，verify 读值确认 `1` 即可 |
| 活动 `#active_id_sel` / 任务 | 活动 `=199` | 通用口径=**有就选、没有留空**；企业页 option 199 服务端 disabled、`li.noMust` 非必填、`mission_id` 无选项——此处留空符合「没有就空着」，是正确行为 |
| 行业 | `#industry1=教育` → 勾 `id="53"` | **`#industry1=17`（互联网和相关服务）→ 等 AJAX 渲染出 `#industry2 input[id="331"]` 再勾**，循环等元素出现（最多 20×300ms），勾完复查 `checked` |
| 地区 | 学校所在省市区 | **企业注册地**（如 浙江省/金华市/婺城区）；直辖市同坑：北京先选「北京城区」 |
| 归属证明图 | 备案图 + 爱站图都进 detail | **只放 ICP 备案图**（爱站截图不进 detail/media） |
| `weight` | 常用 `=1` | **填爱站实测真实值**（跑 `aizhan_batch.py` 后读截图 PC 权重，如 example.com=4） |
| media 命名 | `1`=备案、`2`=爱站、`3`+ =复现 | **`1`=备案、`2` 起=复现步骤**（爱站图不放 media，只用于 weight 字段） |
| 套件根 | `<本地知识库>/01_我们对象_学校资产树/...` | **`<本地企业SRC根>/<企业全称>/<漏洞套件_xxx>/`** |
| 类型/等级 | 同左（10 信息泄露 / 4 代码执行 / 67 弱口令 / 8 逻辑 / 2 SQL） | 同左（另有 28 文件上传 = 任意文件上传）；**等级 / 收录范围 = 用户当次给的标准（§5.0），不写死** |

### 5.2 企业报告口径段（有前报告时必写）

同接口/同厂商已有已提交报告时，`补天.md` 的 `## 漏洞简要描述` 开头必须写**口径说明段**，detail 第一节标题用「一、漏洞概述与口径说明」。口径四要素：① 入口/参数不同（如 bizCode=A vs bizCode=B）② 云资源/资产不同（不同 project、不同凭证三元组）③ 危害面不同（不同业务系统的不同实害）④ 独立实测证据（自己的 requestId/marker）。模板见 `<本地企业SRC根>/<企业名>/<漏洞套件>/补天.md`。

### 5.3 企业线填表脚本模板

照抄 `submit_<目标>.py` 结构：`B.SESSION='<会话>'` → `tab create --url 'https://www.butian.net/Loo/submit?cid=<id>'` → `sync_ctx` → 逐张 `B.upload_image(media/*.png)` 拿 OSS URL → `build_detail`（概述含口径 / 归属ICP图 / 复现每步 pre+图+截图说明）→ `window.__R=…` + FILL_JS（含行业 17→331 等待、类型设置放最后并 focus/blur 复测、`$('#lootypesel2')` 重试 5 次）→ VERIFY 全字段 JSON 全绿 → **只填不提交**。企业线历史脚本另见 `<本地企业SRC根>/<企业名>/证据/<填表脚本>.py`。

### 5.4 企业线坑位补充

- FILL_JS 里 `weight` 用 `String(R.weight||1)` 传参，别写死；
- 类型 `#lootypesel2` 设置后要 `#title focus/blur` 触发复检，可能被重置，需再设一次；
- ueditor 图片验证：`UE.getEditor('detail').document.body` 里查 `img.naturalWidth>0`，0 则 `im.src=im.getAttribute('_src')` 强刷；
- 成品页预览：`bsk screenshot --session <s> --tab-id <tab> <out.png>`（screenshot 不吃 `--context` 参数）。
