# 🎬 意识边界 - AI 视频生成项目

> **Consciousness Boundary** - A Complete AI Video Production Pipeline
> 
> 从小说到视频的自动化全流程生产系统 | 原创科幻 IP

[![GitHub repo size](https://img.shields.io/github/repo-size/BiQing-hc/consciousness-boundary)](https://github.com/BiQing-hc/consciousness-boundary)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-in%20development-green)](https://github.com/BiQing-hc/consciousness-boundary)

---

## 📖 项目简介

**《意识边界》** 是一部原创科幻作品，探讨意识上传、数字永生、真实与虚拟的边界等主题。

本项目实现了从**小说创作 → 分集脚本 → AI 视频提示词**的完整自动化流程，适配抖音（9:16 竖屏）和 B 站（16:9 横屏）双平台。

### 🎯 核心特色

- ✅ **原创科幻 IP** - 不模仿《三体》等现有作品，独立世界观
- ✅ **全流程自动化** - Python 脚本 + AI 工具链
- ✅ **双平台适配** - 抖音竖屏 + B 站横屏
- ✅ **模块化设计** - 小说/脚本/提示词分离，易于迭代
- ✅ **开源可扩展** - 欢迎贡献和改进

---

## 📚 故事简介

> **如果 AI 能完美模拟你的记忆、性格、情感，那它和你有什么区别？**

### 背景设定（2045-2050 年）

2045 年，一家名为"深维科技"的公司宣布实现了**意识上传**。他们声称可以通过脑机接口扫描完整的大脑神经连接，用 AI 模拟意识活动，上传到云端实现"数字永生"。

但问题是：**上传的"意识"是真实的你，还是一个高级 AI 模拟？**

### 核心冲突

| 阵营 | 立场 | 代表人物 |
|------|------|----------|
| 上传派 | 支持意识上传，追求永生 | 深维科技 CEO、部分科学家 |
| 怀疑派 | 质疑上传的真实性 | 主角团队、伦理学家 |
| 监管派 | 要求严格管控技术 | 政府、国际组织 |
| 激进派 | 要强制全人类上传 | 极端技术主义者 |

### 主角设定

**林深**（32 岁）：神经科学家 + AI 研究员
- 研究脑机接口和意识建模
- 妻子苏雨一年前去世，他一直在研究能否"复活"她
- 核心动机：不是拯救人类，而是想再见妻子一面

---

## 📊 当前进度

### 小说创作

| 卷数 | 章节 | 状态 | 字数 |
|------|------|------|------|
| **第一卷：镜像** | 第 1-5 章 | ✅ 完成 | ~27,500 字 |
| **第二卷：边界** | 第 6-10 章 | ✅ 完成 | ~40,000 字 |
| **第三卷：觉醒** | 第 11-15 章 | ⏳ 待创作 | - |
| **第四卷：融合** | 第 16-20 章 | ⏳ 待创作 | - |
| **总计** | **20 章** | **50% 完成** | **~67,500 / ~150,000 字** |

### 视频制作

| 集数 | 标题 | 脚本 | 提示词 | 视频生成 |
|------|------|------|--------|----------|
| S01E01 | 来自逝者的邮件 | ✅ | ✅ | ⏳ |
| S01E02 | 深维科技 | ✅ | ✅ | ⏳ |
| S01E03 | 数字副本 | ✅ | ✅ | ⏳ |
| S01E04 | 异常信号 | ✅ | ✅ | ⏳ |
| S01E05 | 追捕开始 | ✅ | ✅ | ⏳ |
| S01E06-S01E10 | 第二卷 | ⏳ | ⏳ | ⏳ |

**统计**: 5 集脚本完成，181 个镜头，181 条 AI 提示词

---

## 📁 目录结构

```
consciousness-boundary/
├── 01_novels/              # 小说原稿
│   ├── 意识边界/
│   │   ├── novel.md        # 完整小说（10 章）
│   │   └── 快速开始_意识边界.md
│   └── 深空回响/           # 早期版本（已弃用）
├── 02_scripts/             # 分集脚本
│   ├── 意识边界/           # 第一卷脚本（S01E01-S01E05）
│   └── 深空回响/           # 早期版本（已弃用）
├── 03_videos/              # AI 视频提示词
│   └── 意识边界/           # S01E01-S01E05_prompts.json
├── 05_docs/                # 项目文档
│   ├── 意识边界_项目进度.md
│   └── 进度报告.md
├── 06_scripts/             # Python 自动化脚本
│   ├── start.py            # 快速启动
│   ├── project_manager.py  # 项目管理
│   ├── prompt_optimizer.py # 提示词优化
│   └── progress_tracker.py # 进度追踪
├── 07_config/              # 配置文件
├── templates/              # 模板文件
│   ├── novel_template.md
│   ├── script_template.md
│   └── episode_record_template.md
├── README.md               # 本文件
└── .gitignore
```

---

## 🛠️ 工作流程

### 阶段 1: 小说创作 ✅

```bash
# 小说文件位置
01_novels/意识边界/novel.md
```

- 使用 AI 辅助创作
- 每章约 6,000-8,000 字
- 包含世界观设定、角色介绍、章节目录

### 阶段 2: 脚本改编 ✅

```bash
# 脚本文件位置
02_scripts/意识边界/S01E01_来自逝者的邮件.md
```

- 每集约 15 分钟，30-45 个镜头
- 包含：镜头列表、台词汇总、音效需求、视觉风格参考

### 阶段 3: AI 视频提示词生成 ✅

```bash
# 提示词文件位置
03_videos/意识边界/S01E01_prompts.json
```

- JSON 格式，包含中英文提示词
- 适配即梦/可灵/Runway 等 AI 视频工具
- 包含负面提示词和镜头运动说明

### 阶段 4: 视频生成 ⏳

1. 打开即梦 (https://jimeng.jianying.com/) 或可灵 (https://kling.kuaishou.com/)
2. 复制 JSON 中 `cn` 字段提示词
3. 选择画幅比例（9:16 或 16:9）
4. 生成视频并保存

### 阶段 5: 后期制作 ⏳

- 剪辑：剪映（抖音）/ 必剪（B 站）
- 配音：ElevenLabs / Azure TTS
- 字幕：剪映内置 / Arctime
- 配乐：抖音音乐库 / B 站音乐库

---

## 🚀 快速开始

### 方式 1: 使用启动脚本

```bash
cd consciousness-boundary
python 06_scripts/start.py
```

### 方式 2: 查看项目进度

```bash
python 06_scripts/progress_tracker.py
```

### 方式 3: 管理项目

```bash
# 查看所有项目
python 06_scripts/project_manager.py list

# 查看项目详情
python 06_scripts/project_manager.py info --name "意识边界"
```

---

## 🎨 技术栈

| 类别 | 工具/技术 |
|------|----------|
| **小说创作** | AI 助手（Hermes Agent） |
| **脚本编写** | Markdown + 自定义模板 |
| **视频生成** | 即梦、可灵、Runway Gen-2 |
| **语音合成** | ElevenLabs、Azure TTS |
| **视频剪辑** | 剪映、必剪、DaVinci Resolve |
| **自动化** | Python 3.x |
| **版本控制** | Git + GitHub |

---

## 📺 发布平台

### 抖音（竖屏 9:16）

- 时长：3-5 分钟精华版
- 节奏：快节奏，前 3 秒抓住注意力
- 标题风格：悬念式、情感式

### B 站（横屏 16:9）

- 时长：15 分钟完整版
- 节奏：电影级叙事节奏
- 标题风格：信息量大、包含关键词

---

## 📝 核心台词

> "如果 AI 能完美模拟你的记忆、性格、情感，那它和你有什么区别？"

> "我们害怕的不是死亡，而是被遗忘。"

> "当虚拟和现实无法区分，'真实'还有什么意义？"

> "她不是我妻子，但她记得我们的一切。那我该叫她什么？"

---

## 🤝 贡献指南

欢迎贡献！你可以：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

---

## 📧 联系方式

- **GitHub**: [@BiQing-hc](https://github.com/BiQing-hc)
- **项目仓库**: [consciousness-boundary](https://github.com/BiQing-hc/consciousness-boundary)

---

## 🌟 致谢

感谢所有为这个项目做出贡献的开发者、创作者和 AI 工具！

---

*最后更新：2026-04-16 | 版本：v2.0*
