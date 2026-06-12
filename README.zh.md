<p align="center">
  <img src="logo.svg" width="60" alt="World Cup 2026 Roast logo">
</p>

<h1 align="center">World Cup 26 照妖镜</h1>

<p align="center">
  <em>AI 驱动的世界杯毒舌吐槽分析器 — 一键截图、转发必备</em>
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

---

## 概述

World Cup 26 照妖镜自动从 ESPN 和 CCTV 接口抓取比赛数据（阵容、事件、统计），然后用毒舌提示词喂给大语言模型。结果是一份包含 15 张卡片的报告，涵盖战术分析到搭讪语录，全部设计成适合截图分享的格式。

## 截图展示

| 比赛概要 | 分析(上) | 分析(中) | 分析(下) |
|---|---|---|---|
| ![summary](case/South_Korea_vs_Czechia_summary.png) | ![analysis a](case/South_Korea_vs_Czechia_analysis_a.png) | ![analysis b](case/South_Korea_vs_Czechia_analysis_b.png) | ![analysis c](case/South_Korea_vs_Czechia_analysis_c.png) |

## 功能

- **自动 ID 发现** — CCTV 比赛 ID 通过 `season_game_list` 接口自动解析，无需手动映射。
- **比分牌 + 时间线 + 数据表** — 报告开头包含比分、队徽、带国旗表情的事件、关键统计一目了然。
- **15 张 AI 生成卡片** — 全场吐槽、吐槽赢家、吐槽输家、最佳球员、最差球员、比赛转折点、战术点评、裁判、关键数据、给赢家的建议、给输家的建议、前景预测、搭讪语录、伪球迷怎么吹？、人生道理。
- **4 区段 PNG 导出** — 使用 `html2canvas` + 下载队列，支持单区段下载或一键全部下载。
- **中英文双语** — 通过 Streamlit session state 实时切换。
- **重试 + 兜底** — 优先尝试 OpenCode 免费通道（3 次重试），失败后自动切换到 SiliconFlow。

## 快速开始

### 在线体验

👉 **[fwc2026.streamlit.app](https://fwc2026.streamlit.app)**

### 本地运行

```bash
# 1. 克隆仓库
git clone https://github.com/gokuscraper/worldcup26-roast.git
cd worldcup26-roast

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置 API 密钥
# 创建 .streamlit/secrets.toml，内容：
# OPENCODE_API_KEY = "sk-your-opencode-key-here"

# 4. 启动
streamlit run streamlit_app.py
```

### API 密钥

| 密钥 | 必须 | 获取地址 |
|---|---|---|
| `OPENCODE_API_KEY` | 是 | [OpenCode](https://opencode.ai) 免费通道 |
| `SILICON_API_KEY` | 可选（兜底） | [SiliconFlow 控制台](https://cloud.siliconflow.cn) |

## 项目结构

```
worldcup26-roast/
├── streamlit_app.py          # 首页 — 比赛列表
├── pages/
│   └── 1_Analysis.py         # 比赛详情 + AI 吐槽报告
├── lib/
│   ├── ai.py                 # 毒舌提示词、API 调用、重试 + 兜底
│   ├── match_data.py         # ESPN 接口抓取、CCTV ID 映射、队旗
├── locales/
│   ├── zh.json               # 中文界面文案
│   └── en.json               # 英文界面文案
├── i18n.py                   # 国际化辅助
├── logo.svg                  # Logo
└── requirements.txt
```

## 工作原理

```mermaid
graph LR
    A["选择比赛"] --> B["ESPN API"]
    B --> C["阵容、事件、统计"]
    C --> D["比分牌 + 数据表"]
    D --> E["点击 AI 分析"]
    E --> F["格式化提示词 + 比赛数据"]
    F --> G["OpenCode API (3 次重试)"]
    G -- "失败" --> H["SiliconFlow 兜底"]
    G --> I["解析 JSON"]
    H --> I
    I --> J["15 卡片 + 4 PNG 区段"]
```

1. **选择比赛** — 从 ESPN 拉取已完赛的世界杯比赛列表。
2. **查看详情** — 点击比赛加载阵容、换人、事件、双方统计数据。
3. **AI 分析** — 用户触发 AI 分析。比赛数据格式化成提示词发送给语言模型（OpenCode 免费通道 + 重试；SiliconFlow 兜底）。
4. **生成报告** — 返回的 JSON 驱动 15 张卡片，分为 4 个截图区段。
5. **分享** — 每个区段可通过 `html2canvas` 下载为高清 PNG。

## 技术栈

| 层 | 技术 |
|---|---|
| 前端 | [Streamlit](https://streamlit.io)（单页应用） |
| AI 模型 | DeepSeek V4 Flash（免费） via [OpenCode](https://opencode.ai) + [SiliconFlow](https://siliconflow.cn) 兜底 |
| 比赛数据 | [ESPN API](https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world) + [CCTV API](https://cbs-u.sports.cctv.com) |
| 截图 | [html2canvas](https://html2canvas.hertzen.com) |
| 部署 | [Streamlit Cloud](https://streamlit.io/cloud) |
| 许可证 | Apache 2.0 |

## 许可证

[Apache 2.0](LICENSE)
