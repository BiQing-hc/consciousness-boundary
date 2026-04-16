#!/usr/bin/env python3
"""
进度追踪器 - 追踪项目制作进度，生成统计报告
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List

PROJECT_ROOT = Path("/mnt/e/hermes-workspace/video_AI")


def get_project_status(novel_name: str) -> Dict:
    """
    获取项目状态
    
    Returns:
        项目状态字典
    """
    novel_dir = PROJECT_ROOT / "01_novels" / novel_name
    script_dir = PROJECT_ROOT / "02_scripts" / novel_name
    video_dir = PROJECT_ROOT / "03_videos" / novel_name
    prompts_dir = PROJECT_ROOT / "06_scripts" / novel_name
    
    # 统计文件
    novel_exists = (novel_dir / "novel.md").exists()
    scripts = list(script_dir.glob("S*.md")) if script_dir.exists() else []
    videos_douyin = list(video_dir.glob("*_抖音.mp4")) if video_dir.exists() else []
    videos_bilibili = list(video_dir.glob("*_B 站.mp4")) if video_dir.exists() else []
    prompts = list(prompts_dir.glob("*_prompts.json")) if prompts_dir.exists() else []
    
    # 统计集数
    total_episodes = len(scripts)
    episodes_with_prompts = len(prompts)
    episodes_with_video_douyin = len(videos_douyin)
    episodes_with_video_bilibili = len(videos_bilibili)
    
    return {
        "novel_name": novel_name,
        "novel_completed": novel_exists,
        "total_episodes": total_episodes,
        "scripts_completed": total_episodes,
        "prompts_generated": episodes_with_prompts,
        "videos_douyin": episodes_with_video_douyin,
        "videos_bilibili": episodes_with_video_bilibili,
        "progress": {
            "script": f"{total_episodes}/{total_episodes}" if total_episodes > 0 else "0/0",
            "prompt": f"{episodes_with_prompts}/{total_episodes}" if total_episodes > 0 else "0/0",
            "video_douyin": f"{episodes_with_video_douyin}/{total_episodes}" if total_episodes > 0 else "0/0",
            "video_bilibili": f"{episodes_with_video_bilibili}/{total_episodes}" if total_episodes > 0 else "0/0",
        }
    }


def generate_report() -> str:
    """生成项目进度报告"""
    novels_dir = PROJECT_ROOT / "01_novels"
    
    if not novels_dir.exists():
        return "暂无项目"
    
    projects = [d.name for d in novels_dir.iterdir() if d.is_dir()]
    
    report = []
    report.append("=" * 60)
    report.append("🎬 AI 视频生成一人公司 - 项目进度报告")
    report.append(f"📅 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 60)
    report.append("")
    
    for project in sorted(projects):
        status = get_project_status(project)
        
        report.append(f"📖 《{project}》")
        report.append("-" * 40)
        
        # 小说状态
        novel_status = "✅" if status["novel_completed"] else "❌"
        report.append(f"  小说：{novel_status}")
        
        # 进度条
        total = status["total_episodes"]
        if total > 0:
            script_pct = int(status["prompts_generated"] / total * 100)
            video_pct = int(status["videos_douyin"] / total * 100)
            
            report.append(f"  脚本：{status['progress']['script']} (100%)")
            report.append(f"  提示词：{status['progress']['prompt']} ({script_pct}%)")
            report.append(f"  视频 (抖音): {status['progress']['video_douyin']} ({video_pct}%)")
            report.append(f"  视频 (B 站): {status['progress']['video_bilibili']}")
        else:
            report.append("  暂无剧集")
        
        report.append("")
    
    # 总体统计
    report.append("=" * 60)
    report.append("📊 总体统计")
    report.append("-" * 40)
    
    total_scripts = 0
    total_videos = 0
    
    for project in projects:
        status = get_project_status(project)
        total_scripts += status["scripts_completed"]
        total_videos += status["videos_douyin"] + status["videos_bilibili"]
    
    report.append(f"  项目总数：{len(projects)}")
    report.append(f"  总脚本数：{total_scripts}")
    report.append(f"  总视频数：{total_videos}")
    report.append("")
    
    return "\n".join(report)


def update_docs():
    """更新 05_docs 中的制作记录"""
    docs_dir = PROJECT_ROOT / "05_docs"
    report = generate_report()
    
    # 更新制作记录
    record_file = docs_dir / "进度报告.md"
    record_file.write_text(f"""# 📊 项目进度报告

{report}

---
*自动生成，最后更新：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
""", encoding="utf-8")
    
    print(f"✓ 进度报告已更新：{record_file}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="进度追踪器")
    parser.add_argument("--project", "-p", help="项目名称 (可选)")
    parser.add_argument("--update", "-u", action="store_true", help="更新文档")
    
    args = parser.parse_args()
    
    if args.project:
        status = get_project_status(args.project)
        print(json.dumps(status, ensure_ascii=False, indent=2))
    else:
        print(generate_report())
    
    if args.update:
        update_docs()


if __name__ == "__main__":
    main()
