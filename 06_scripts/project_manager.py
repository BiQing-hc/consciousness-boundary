#!/usr/bin/env python3
"""
项目管理器 - AI 视频生成一人公司
功能：创建小说项目、脚本目录、管理项目结构
"""

import os
import sys
from datetime import datetime
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path("/mnt/e/hermes-workspace/video_AI")

# 目录结构
DIR_STRUCTURE = {
    "01_novels": ["小说原稿"],
    "02_scripts": ["分集脚本"],
    "03_videos": ["视频文件"],
    "04_assets": ["素材资源", "images", "audio", "fonts"],
    "05_docs": ["项目文档"],
    "06_scripts": ["Python 脚本"],
    "07_config": ["配置文件"],
    "templates": ["模板文件"],
}


def create_novel_project(novel_name: str, genre: str = "都市") -> Path:
    """
    创建新的小说项目
    
    Args:
        novel_name: 小说名称
        genre: 小说类型
    
    Returns:
        项目目录路径
    """
    # 清理名称
    safe_name = "".join(c for c in novel_name if c.isalnum() or c in "._- ")
    safe_name = safe_name.strip()
    
    # 创建目录
    novel_dir = PROJECT_ROOT / "01_novels" / safe_name
    script_dir = PROJECT_ROOT / "02_scripts" / safe_name
    video_dir = PROJECT_ROOT / "03_videos" / safe_name
    config_dir = PROJECT_ROOT / "07_config"
    
    for d in [novel_dir, script_dir, video_dir]:
        d.mkdir(parents=True, exist_ok=True)
        print(f"✓ 创建目录：{d}")
    
    # 创建小说文件
    novel_file = novel_dir / "novel.md"
    if not novel_file.exists():
        novel_file.write_text(f"""# 《{novel_name}》

## 基本信息

- **作者**: [你的名字]
- **类型**: {genre}
- **状态**: 连载中
- **创建日期**: {datetime.now().strftime('%Y-%m-%d')}
- **目标平台**: 抖音 / B 站

## 故事简介

[待填写]

## 世界观设定

[待填写]

## 主要角色

| 角色名 | 性别 | 年龄 | 身份 | 特点 |
|--------|------|------|------|------|
| | | | | |

## 章节目录

### 第一卷

- 第 1 章 [待填写]
- 第 2 章 [待填写]

---

## 正文

### 第 1 章

[待填写]
""")
        print(f"✓ 创建小说文件：{novel_file}")
    
    # 创建配置文件
    config_file = config_dir / f"{safe_name}.yaml"
    if not config_file.exists():
        config_file.write_text(f"""# {novel_name} - 项目配置

project:
  name: "{novel_name}"
  genre: "{genre}"
  created: "{datetime.now().strftime('%Y-%m-%d')}"

video:
  # 抖音配置 (9:16 竖屏)
  douyin:
    aspect_ratio: "9:16"
    resolution: "1080x1920"
    duration: "60-180"  # 秒
    
  # B 站配置 (16:9 横屏)
  bilibili:
    aspect_ratio: "16:9"
    resolution: "1920x1080"
    duration: "180-600"  # 秒

ai_tools:
  # 视频生成工具优先级
  video_generation:
    - "jimeng"  # 即梦
    - "kling"   # 可灵
    - "runway"  # Runway
    - "svd"     # 本地 SVD
  
  # 语音合成
  tts: "elevenlabs"
  
  # 字幕
  subtitle: "whisper"

output:
  format: "mp4"
  fps: 24
""")
        print(f"✓ 创建配置文件：{config_file}")
    
    # 创建第一集脚本
    script_file = script_dir / "S01E01_待填写.md"
    script_file.write_text(f"""# S01E01 [待填写本集标题]

## 基本信息

| 项目 | 内容 |
|------|------|
| 集数 | 第 1 集 |
| 小说 | 《{novel_name}》 |
| 时长 | 约 2 分钟 (抖音) / 5 分钟 (B 站) |
| 状态 | 待创作 |

## 分镜脚本

### 场景 1: [待填写]

| 镜头 | 画面描述 | 台词/旁白 | 时长 | AI 提示词 |
|------|----------|-----------|------|-----------|
| 1-1 | | | 5s | |

---
*创建日期：{datetime.now().strftime('%Y-%m-%d %H:%M')}*
""")
    print(f"✓ 创建首集脚本：{script_file}")
    
    print(f"\n🎉 项目《{novel_name}》创建完成！")
    print(f"📁 项目目录：{novel_dir}")
    return novel_dir


def list_projects() -> None:
    """列出所有项目"""
    novels_dir = PROJECT_ROOT / "01_novels"
    if not novels_dir.exists():
        print("暂无项目")
        return
    
    projects = [d for d in novels_dir.iterdir() if d.is_dir()]
    if not projects:
        print("暂无项目")
        return
    
    print("\n📚 现有项目:\n")
    for p in sorted(projects):
        scripts_count = len(list((PROJECT_ROOT / "02_scripts" / p.name).glob("*.md"))) if (PROJECT_ROOT / "02_scripts" / p.name).exists() else 0
        videos_count = len(list((PROJECT_ROOT / "03_videos" / p.name).glob("*.mp4"))) if (PROJECT_ROOT / "03_videos" / p.name).exists() else 0
        print(f"  📖 {p.name}")
        print(f"     脚本：{scripts_count}集 | 视频：{videos_count}个\n")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="AI 视频项目管理器")
    parser.add_argument("action", choices=["create", "list"], help="操作类型")
    parser.add_argument("--name", "-n", help="小说名称")
    parser.add_argument("--genre", "-g", default="都市", help="小说类型")
    
    args = parser.parse_args()
    
    if args.action == "create":
        if not args.name:
            print("❌ 错误：创建项目需要指定名称 (--name)")
            sys.exit(1)
        create_novel_project(args.name, args.genre)
    elif args.action == "list":
        list_projects()


if __name__ == "__main__":
    main()
