---
name: butian-report
description: 补天平台（butian.net）漏洞报告撰写与提交规范：按补天 /Loo/submit 前端字段顺序，把复现套件（补天.md + media 截图）填成一份可提交的漏洞报告，支持单份与同会话多标签批量填写（只填不点提交）。覆盖等级口径（RCE 高危；SQL/逻辑/弱口令等中危；信息泄露按量级分档）、危害表述口径（实测拿到的全部数据如实写全、不得删哈希、不得写理论破解）、漏洞类型选择（RCE 报命令执行/代码执行而非 SQL）、SQL 专用数据包/注入参数、详细细节=指令模块→截图→截图说明、文档/图片 OSS 上传、厂商搜索下拉与未注册厂商规则、以及前端联动会重置漏洞类型的坑。触发词：补天/butian/butian.net/提交补天漏洞/补天报告/补天.md/补天详细细节/填补天页面/补天批量提交/补天等级。
version: "1.0"
agent_created: true
tags: ["butian", "report", "src", "submission", "workflow", "batch"]
---

# butian-report · 补天漏洞报告撰写与提交规范

> 用途：把已复现好的漏洞套件（`补天.md` + `media/`）转成补天 `/Loo/submit` 页面里可提交的一份报告；单份按前端顺序一次填完，多份用同一浏览器会话多开标签批量填。
> 铁律：**只填不提交**（提交由用户点）；**字字实际**；**顺序固定**；**不跳步**。

## 0. 输入套件（先检查）

典型套件目录（例：`...\通杀台账_按武器线\03_SQLi\...\<学校>_<host>_<漏洞点>\`）：

| 文件 | 作用 |
|---|---|
| `补天.md` | 无图版、可直接粘进补天的正文：标题 / 漏洞URL / 最后一步数据包 / 注入参数 / 详细细节（三步指令脚本）/ 漏洞简要描述 / 修复方案 |
| `media/` | 数字命名：`1.png`=ICP备案、`2.png`=爱站权重、`3.png` 起=各步复现真终端截图（顺序对应详细细节步骤）。**12-31 起套件只出 `补天.md` + `media/`，不再有 docx / EDUSRC.md** |

- 同一学校多个端点共用同一套 `media` 图（先核 MD5 一致），OSS 图 URL 复用，不重复上传。
- 先读 `补天.md` 与 `media` 图片内容：详细细节的图注要按**图上真实输出**来写，别照抄脚本预期。

---

## 1. 口径（硬规则，不得自创）

### 1.1 等级标准
| 漏洞 | 等级 |
|---|---|
| RCE（命令执行 / 代码执行 / 反序列化等可执行）| **高危** |
| SQL 注入（不论报错/盲注/堆叠/时间）| **中危** |
| 逻辑漏洞 | **中危** |
| 弱口令 | **中危** |
| 其他大部分漏洞 | **中危** |
| 普通信息泄露（手机号、姓名等）| **低危** |
| 未授权导致大量身份证等敏感信息泄露 | 按量级分档逐档上调：100~1000 / 1000~1万 / 1万~10万 / 10万+，**最高封顶高危** |

### 1.2 危害表述（补天的收录口径）
- **实际拿到什么就写什么，全量写**：字段、条数、身份证/姓名/手机号、库名、SQL 账号权限（sysadmin/db_owner）、口令哈希、`xp_cmdshell` 执行结果、命令回显等，一个都不能瞒。
- **密码哈希**：补天只在**单独把密码/哈希当作漏洞影响点**时不收（那是 EDU 的偏好）；但如果是通过 SQL 注入拖出来的，哈希就是证明数据之一，**必须在简要描述和详细细节里写出来**，不能因为“补天不收密码哈希”就删掉。
- 危害要写足（“可拖出 2375 条教职工记录、232 条完整 18 位身份证…”），但**只写实测结果**；不得伪造、不得写“理论上哈希可破解/理论上可登录”这类没验证的推断。
- 单独的密码/弱口令类提交：必须证明**能登录**（明文实测登录；哈希已破解或可直接复用登录），否则不单独作为漏洞点。
- 简要描述里**不要写漏洞 URL**（页面提示明确要求）。

### 1.3 漏洞类型（`#lootypesel2`）
- SQL 注入进一步做到 RCE → 选 **命令执行**（xp_cmdshell/系统命令）或 **代码执行**（任意代码），按危害最大的报，**不要报 SQL注入**。
- 纯 SQL 注入 → **SQL注入**（2）。
- 其他按实际：代码执行(4)、逻辑漏洞(8)、弱口令(67)、文件上传(28)、信息泄露(10)、配置错误(68)…
- 只有**漏洞类别=Web漏洞 且 漏洞类型=SQL注入** 时才出现「数据包」「注入参数」两个字段；选命令执行/代码执行时这俩字段自动隐藏，不填（`补天.md` 里的“最后一步数据包/注入参数”仅用于 SQL 类型）。
- 漏洞类别选 Web漏洞（`#selCate=1`）；漏洞类型的第一层选 事件型（`#attribute_sel=1`）。

### 1.4 详细细节格式（= `补天.md` 的详细细节）
- 结构固定：`一、漏洞概述` → `二、目标归属证明`（ICP 备案图 + 爱站权重图 + 每张图的说明；证明域名归属与权重≥1）→ `三、复现过程`。
- 每步固定三段：**指令模块**（可直接跑的 python/脚本/SQL 命令，**不要给原始 HTTP 数据包**，数据包只进 SQL 专用字段）→ **截图**（补天 OSS URL）→ **截图说明**（按图上的真实数字写）。
- 详细细节必须有 OSS 图（编辑器要求），不能用本地路径/base64/localhost。
- 编辑器 20000 字上限；普通一份 3 步约 7000~8000 字，没问题。

### 1.5 其余字段
- 漏洞权重（补天页面原话，满足任一即选 `权重≥1`，否则 `权重=0`；选错会驳回或奖励发放错误）：①百度/百度移动权重≥1；②谷歌权重≥3；③所属类型为高校/政府机构域名（即以 `edu.cn` 或 `gov.cn` 结尾的域名，即使爱站权重为 0 也选 `权重≥1`）。厂商库搜不到也能按未注册厂商交，权重按此判。
- 参与的活动：按当前页面可选项填（常用 `199 新春第二弹 | 公益SRC`）；参与的任务留空。
- 附件：只有**单靠指令模块复现不出来**（必须附 py 脚本/工具）才上传 zip/rar；能复现就不传。
- 所属行业：`教育`(13) → 行业分类 `教育相关及其他`（checkbox id=53）。
- 所属地区：省/市/区（如 河南省/南阳市/宛城区；湖南省/永州市/零陵区）；可放宽但尽量贴学校所在地。
- 匿名提交：**勾选**；厂商联系方式：**留空**；用户协议：勾选。

---

## 2. 单份填写顺序（严格按前端从上到下，一趟走完）

> 不许跳着填、不许回头补。之前跳着填导致漏洞类型被联动重置、返工两次。

1. **厂商名称**（`#qrm-input` + hidden `input[name=select_company_id]`）
   - 输入校名 → 等 1.5~2s → 下拉 `.qrm-select-border li` 里点 `companyid="<id><校名>"`（如 `888某学院`）。
   - 补天库搜不到该厂商（`/Loo/getCompanyList` 返回空数组，如未注册院校）：直接输入全称、`select_company_id` 留空；页面按“未注册厂商”处理，公益 SRC 活动仍可选——**正常提交**（权重≥1 即可收录）。
   - **选完厂商后必须触发了它的 blur 并等联动完成**（见 §5 的坑），后续不能再碰它。
2. **域名或 IP**：`input[name="host"]` 填标准主域名（如 `nyist.edu.cn` / `yongzhouzhiyuan.cn`）。
3. **漏洞类别**：`#selCate` = 1（Web漏洞）。
4. **漏洞标题**：`#title`，格式 `单位+系统+接口+漏洞`（例：某学院科研管理系统RoleUser_List接口存在SQL注入致RCE漏洞）。
5. **漏洞 URL**：`input[name="url[]"]` = 漏洞地址（`补天.md` 的 漏洞URL）。
6. **漏洞类型**：`#attribute_sel`=1（事件型）；`#lootypesel2` = 3/4/2/…（按 §1.3）。
7. **漏洞权重**：`select[name="weight"]` 按 §1.5 判（满足任一：百度/百度移动≥1；谷歌≥3；域名以 edu.cn/gov.cn 结尾 → 选 1，否则 0）。
8. **漏洞等级**：`#level` = 2 高危 / 1 中危 / 0 低危（按 §1.1）。
9. **参与的活动**：`#active_id_sel` = 199（以页面实际活动为准）。
10. **参与的任务**：留空。
11. **简要描述**：`#description`（按 §1.2；不写 URL）。
12. **详细细节**：UEditor，`UE.getEditor('detail').setContent(html)` + `sync()`（按 §1.4 生成 HTML）。
13. **附件**：默认空。
14. **修复方案**：`#repair_suggest`（取 `补天.md` 的修复方案：参数化/最小权限/关 xp_cmdshell/关 customErrors）。
15. **所属行业**：`#industry1` = 13 → 等 AJAX 生成 `#industry2` 下的 checkbox → 勾 `#53` 教育相关及其他。
16. **所属地区**：`#selec1`(省) → wait → `#selec2`(市) → wait → `#selec3`(区)。
17. **匿名提交**：勾 `input[name="anonymous"]`。
18. **协议**：同意框保持勾选（`agree`）。**厂商联系方式不填。**

---

## 3. 单份执行流程（自动化写法）

1. `cooperate sync --tab-id <tab> --json` → 取 `context_id`；后续 `evaluate --session <s> --tab-id <tab> --context <ctx> --unverified --timeout 120s <expr>`。
2. 详细细节 HTML：按 `补天.md` + `media`（OSS URL）生成（HTML 转义、`\n→<br>` 放进 `<pre>`；结构见 §1.4；图 `img src=OSS URL`）。
3. 一段 async JS 内**顺序**执行：厂商 → blur 等联动 → 2~11 → 12 详细细节 → 14~17 → **最后设类型**（等联动落定）→ 匿名 → 只读核验返回。
4. 只读核验（不通过才定点修）：
   - `cid`、`cname`、`type`、`level`、`weight`、`active`、`attr`、`ind=13/true`
   - `region`、`anon=true`、`contact` 空、`proveLen/injectVal`（SQL 类型要非空）
   - 详细细节 `getContent()` 字符数、`<pre>` 数=3、`<img>` 数=5（且 iframe 内每张图 `complete && naturalWidth>0`）
   - 无可见的 `.tips[rel="error"]` 非空报错
   - `document.activeElement` 不是 `qrm-input`
   - 设完类型后做一次「聚焦再 blur 别的输入框」复测，type 不变才算稳。

---

## 4. 批量方案（同浏览器同会话多开）

- 前提：补天会话已登录；`bsk` 的 session（如 `ntwp`）可用。
- 开标签：`bsk tab create --session <s> --url https://www.butian.net/Loo/submit --no-active --json` → 拿 `tab_id`；开 N 个（一份一个标签，互不干扰，同浏览器同一会话）。
- 每标签独立：`cooperate sync --tab-id <t>` 取 context；`evaluate --context <ctx> --tab-id <t> --unverified --timeout 120s`。
- 同一份流水线逐标签跑：厂商 → blur → 顺序字段 → 详细细节（base64 分 3000 字符块 `window.__bt_detail += '...'` 注入，再 `TextDecoder` 解码后 `setContent`）→ 最后设类型 → 核验。
- 图片 OSS 复用：同校多端点用同一组 OSS URL；新学校/新图才上传（`fetch('/Home/Ueditor/index?action=uploadimage', FormData 'upfile')`，在补天页面内带 cookie 跑）。
- 节奏：每个标签约 10~15 秒（等待联动）；批量顺序跑、逐页打印核验；失败的只返修该字段。
- 控制权：遇到 `user has control of this tab` / `control context no longer belongs` → 重新 `cooperate sync` 再继续；**用户正在操作的标签不要抢**（优先跳过或提示）。
- 全部填完**不点提交**，汇报每页标题/类型/等级/URL + 标签位置，等用户手动提交。

---

## 5. 前端坑（必须记住，都是踩过的）

1. **漏洞类型会被联动重置为 0**：厂商输入框 blur → `handleInput → handleChangeselCateStatus → selCateChange → getSubCate(/Loo/getCategoryLists)` → 重渲染 `#lootypesel2`（默认 0）。同理改 `#selCate` 也会重渲染。
   → 处理：选完厂商**先显式 blur 并等 ≥2.5s** 让联动落定；**漏洞类型放到所有联动之后（最后）设**；设完别再 focus/blur 厂商框；设完把 `document.activeElement` 落到 body。
2. 漏洞类型=`SQL注入(2)` 时才显示 `#prove`（textarea，数据包，取 `补天.md`「最后一步数据包」整段 HTTP 包）与 `#dataPackage`（input，注入参数，取「注入参数」如 `ReportId` / `TableName`）；改为命令执行(3) 会隐藏这俩字段（值还在但不必填）。
3. 未注册厂商：`select_company_id` 为空、`weightBox` 可见（要设 1）；已注册厂商 weightBox 隐藏但仍把 `weight` 设 1 无害。
4. 行业联动：`#industry1` change → AJAX 生成 `#industry2` 的 checkbox（教育=13 → id=53「教育相关及其他」）；等 1.5s 再勾。
5. 地区联动：`#selec1` → 等 1s → `#selec2` → 等 1s → `#selec3`；跨省选项会整组变化。
6. 详细细节是 UEditor 的 iframe（`#ueditor_0`），不是 textarea；用 `UE.getEditor('detail').setContent()`，并 `sync()`；字符计数上限 20000。
7. 图片必须是补天 OSS（`oss-yg-cztt.yun.qianxin.com/butian-public/...`）；上传返回 JSON `{"state":"SUCCESS","url":"..."}`（响应里斜杠是 `\/`，要 JSON 解析后取 url）。
8. 页面里的 `#lnAgree` 是「提交须知」弹层勾选（有 5 秒阅读等待），不是提交必须我们动的；留给用户提交时处理。
9. `bsk evaluate` 默认 RPC 30s，长 async 脚本要显式 `--timeout 120s`；否则会误报“超时/可能已生效”，此时先只读确认状态再决定，不要盲目重放。
10. tab 被用户提交后会变 `https://www.butian.net/Home/Loo/detail/QTVA-...`；提交后内容不可改（发现口径/描述要改必须趁未提交）。

---

## 6. 生成「补天.md」套件时的要求（供制作端使用）

- 结构：`漏洞标题` / `漏洞URL` / `SQL 最后一步数据包`（仅 SQL 类型；http 原始包） / `注入参数` / `详细细节`（三步、每步一个 ```bash 可执行 python 脚本 + 结果） / `漏洞简要描述`（实际全量危害） / `漏洞修复方案`。
- 多步利用交叉（SQL→开 xp_cmdshell→执行→关闭恢复）要完整三步并写恢复；RCE 用 `id/whoami/ver` 回显（Windows 无 id 时如实写“不是内部或外部命令”并给 whoami/ver）。
- 附 `media/`（`ICP备案.png`、`爱站权重.png`、`1/2/3.png` 按步对应）+ 带图 DOCX 归档。
- 同一学校的多个端点共用同一套图（MD5 校验一致）；RCE 的 3 个点、纯 SQL 的点各自一套 MD，图可复用。

---

## 7. 提交前只读核验清单

- [ ] 厂商名称/域名 IP/漏洞类别/标题/URL/事件型+具体类型/权重≥1/等级/活动199/任务空
- [ ] 简要描述：实际全量危害（含哈希/身份证/条数/RCE 回显），不写 URL
- [ ] 详细细节：概述 + 归属证明（ICP+爱站+图注）+ 三步（指令模块→截图→截图说明）；3 个 `<pre>`、5 张 OSS 图全部加载；无数据包
- [ ] SQL 类型：`#prove` 数据包已填、`#dataPackage` 注入参数已填且字段可见
- [ ] 行业 教育/教育相关及其他；地区省市区；匿名勾选；联系方式空；协议勾选
- [ ] 类型设完后的稳定性复测通过；`activeElement` 为 body
- [ ] 无红色错误提示；`<textarea name="detail">` 已同步
- [ ] 未点击提交

---

## 附：参考实现（脚本）

- `scripts/bt_bsk.py`：bsk 多标签 helper（`sync_ctx(tab_id)` 拿 context、`ev(expr, ctx, tab_id)` 带 `--timeout 120s`、`upload_image(path, ctx)` 走页面 fetch 上传 OSS 返回 url）。用法见脚本内 docstring。

---

## 8. 本地留档（必须做，不能只填网页）

即使已经用本 Skill 自动化填写了补天页面，仍要在套件目录里落一套本地存档，方便以后复盘：
- 把截图从 DOCX 导出到 `media/`（如 `ICP备案.png` / `爱站权重.png` / `统一身份认证登录页.png` / `1.png`~`3.png`，按实际归属材料命名）；
- 用之前的模板生成无图版 `补天.md`：`漏洞标题 / 漏洞URL / 详细细节（三步 ```bash 脚本 + 结果）/ 漏洞简要描述 / 漏洞修复方案`（非 SQL 类不写数据包/注入参数）；
- （12-31 起不再写 EDUSRC.md / DOCX：套件只出 补天.md + media/，无需同步别处）
- 网页上填的标题/描述/详细细节与本地 `补天.md` 必须同源；如果网页填写时改了厂商写法（如老校名注册厂商）或 host（如用学校主域），在回复里向用户点明。
