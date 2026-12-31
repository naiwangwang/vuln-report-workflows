# vuln-report-workflows · 漏洞平台报告工作流技能合集

> 一套 **Agent Skill** 格式的「挖到洞之后」工作流：不同漏洞平台的报告撰写规范、截图流程、表单自动化。按平台组织，持续扩充。

![license](https://img.shields.io/badge/license-MIT-orange)
![format](https://img.shields.io/badge/格式-Agent_Skill-blue)
![platforms](https://img.shields.io/badge/平台-补天✅_EDUSRC⏳_NCC⏳_CNVD⏳-green)

> ⚠️ **免责声明**：仅供**已授权**的安全测试与学习交流。请遵守各平台规则与当地法律法规。

## 🗂 平台索引

### ✅ 补天（butian.net）

| 技能 | 说明 |
|---|---|
| [`butian/butian-report`](butian/butian-report/SKILL.md) | 报告撰写与提交规范：按补天 `/Loo/submit` 字段顺序填表；等级口径（RCE 高危、SQL/逻辑/弱口令中危、信息泄露分档）；危害表述口径（实测数据如实写全）；SQL 专用数据包/注入参数段；「指令→截图→截图说明」细节结构；多标签批量填写。附 `scripts/bt_bsk.py` 自动填表参考脚本 |
| [`butian/butian-selfrun`](butian/butian-selfrun/SKILL.md) | 一条龙自跑流水线：产出 → 全盘复现 → 真终端窗口截图（非渲染伪造）→ 写补天.md → ICP 备案自动查询（含滑块）→ 爱站权重截图 → 自动填表 → VERIFY 全绿。教育线 / 企业线（厂商专属页）双模式 |

### ⏳ 规划中

- **EDUSRC**（教育行业漏洞平台）—— 排队中
- **NCC**（行业漏洞平台，NCC 模板）—— 排队中
- **CNVD** —— 排队中

> 欢迎按现有 `butian/` 的组织方式提 PR 补充其它平台的报告工作流。

## 📖 使用

每个技能文件夹都是标准 Agent Skill（`SKILL.md` 入口），放进技能目录即可：

```
~/.workbuddy/skills/butian-report/
~/.workbuddy/skills/butian-selfrun/
```

## 🗂 结构

```
├── butian/
│   ├── butian-report/          # 撰写与填表规范（+ scripts/bt_bsk.py）
│   └── butian-selfrun/         # 一条龙流水线
├── README.md
└── LICENSE
```

> 注：仓库版本已脱敏（真实目标案例、本机路径替换为占位符），方法论保持完整。

## 相关项目

- [zhychy/web-src-exploit](https://github.com/zhychy/web-src-exploit) — 挖洞之前：Web 作战手册（判据总纲 + 28 份手法索引）
- [zhychy/modian-exam-engine](https://github.com/zhychy/modian-exam-engine) — 单文件 HTML 刷题引擎

## License

[MIT](LICENSE)
