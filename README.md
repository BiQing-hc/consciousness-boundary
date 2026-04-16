# 🎬 AI 视频生成一人公司项目

> 从小说到视频的自动化全流程生产系统
> 目标平台：抖音 (9:16 竖屏) + B 站 (16:9 横屏)

## 项目概述

这是一个完整的 AI 视频生成工作流项目，实现从**小说创作 → 分集脚本 → AI 视频生成**的全流程自动化。

**技术栈**: Python 自动化脚本 + AI 工具链 (即梦/可灵/Runway + ElevenLabs + Whisper)

## 目录结构

```
video_AI/
├── 01_novels/          # 小说原稿
│   └── [小说名称]/
│       └── novel.md
├── 02_scripts/         # 分集脚本
│   └── [小说名称]/
│       ├── S01E01_脚本.md
│       ├── S01E02_脚本.md
│       └── ...
├── 03_videos/          # 生成的视频文件
│   └── [小说名称]/
│       ├── S01E01_视频.mp4
│       └── ...
├── 04_assets/          # 素材资源
│   ├── images/         # 图片素材
│   ├── audio/          # 音频素材
│   └── fonts/          # 字体文件
├── 05_docs/            # 项目文档
│   ├── 制作记录.md
│   └── 发布记录.md
└── templates/          # 模板文件
    ├── novel_template.md
    ├── script_template.md
    └── episode_record_template.md
```

## 工作流程

### 阶段 1: 小说创作
1. 在 `01_novels/[小说名称]/` 中创建小说
2. 使用 `templates/novel_template.md` 作为格式参考

### 阶段 2: 脚本改编
1. 根据小说章节，在 `02_scripts/[小说名称]/` 中创建分集脚本
2. 每集脚本包含：场景描述、角色对话、画面提示、时长等
3. 使用 `templates/script_template.md` 作为格式参考

### 阶段 3: 视频生成
1. 使用 AI 视频工具（如 Runway、Pika、Stable Video Diffusion 等）生成视频
2. 视频文件存入 `03_videos/[小说名称]/`
3. 命名规范：`S01E01_标题.mp4`

### 阶段 4: 记录归档
1. 每集完成后，在 `05_docs/` 中更新制作记录
2. 每集对应一个 md 记录文件，包含：集数、标题、生成时间、使用工具、备注等

## 命名规范

- **小说**: `小说名称/novel.md`
- **脚本**: `S01E01_标题_脚本.md` (Season 01 Episode 01)
- **视频**: `S01E01_标题.mp4`
- **记录**: `S01E01_标题_记录.md`

## 快速开始

### 方式 1: 使用启动脚本 (推荐)

```bash
cd /mnt/e/hermes-workspace/video_AI
python 06_scripts/start.py
```

### 方式 2: 手动创建项目

```bash
# 创建新小说项目
python 06_scripts/project_manager.py create --name "我的小说" --genre "都市"

# 查看所有项目
python 06_scripts/project_manager.py list
```

### 方式 3: 直接开始创作

告诉我："帮我创作一部都市小说"，我会直接开始写小说！

### 完整工作流

```bash
# 1. 创建项目
python 06_scripts/project_manager.py create -n "我的小说" -g "都市"

# 2. 创作小说 (AI 辅助) → 手动编辑 01_novels/我的小说/novel.md

# 3. 创建脚本 → 手动编辑 02_scripts/我的小说/S01E01_xxx.md

# 4. 生成 AI 提示词
python 06_scripts/prompt_optimizer.py -s S01E01_xxx -n "我的小说" -g "都市" -p "抖音"

# 5. 使用提示词在 即梦/可灵/Runway 生成视频

# 6. 查看进度
python 06_scripts/progress_tracker.py --update
```

## 工具推荐

| 用途 | 工具 |
|------|------|
| 小说创作 | 本 AI 助手 |
| 脚本编写 | 本 AI 助手 |
| 视频生成 | Runway Gen-2, Pika Labs, Stable Video Diffusion |
| 语音合成 | ElevenLabs, Azure TTS |
| 字幕制作 | CapCut, 剪映 |
| 视频编辑 | DaVinci Resolve, Premiere Pro |

## 版本

- v1.0 - 项目初始化 (2026-04-16)
