#!/usr/bin/env python3
"""
快速启动脚本 - 一键开始新项目
"""

import sys
from pathlib import Path

# 添加脚本目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from project_manager import create_novel_project, list_projects


def main():
    print("""
╔══════════════════════════════════════════════════════════╗
║     🎬 AI 视频生成一人公司 - 项目启动                      ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    print("请选择操作:")
    print("  1. 创建新项目")
    print("  2. 查看现有项目")
    print("  3. 退出")
    print()
    
    choice = input("请输入选项 (1/2/3): ").strip()
    
    if choice == "1":
        print("\n--- 创建新项目 ---\n")
        novel_name = input("小说名称：").strip()
        if not novel_name:
            print("❌ 名称不能为空")
            return
        
        print("\n小说类型:")
        print("  1. 都市")
        print("  2. 玄幻")
        print("  3. 科幻")
        print("  4. 言情")
        print("  5. 悬疑")
        print("  6. 其他")
        
        genre_choice = input("请选择 (1-6): ").strip()
        genre_map = {
            "1": "都市", "2": "玄幻", "3": "科幻",
            "4": "言情", "5": "悬疑", "6": "其他"
        }
        genre = genre_map.get(genre_choice, "都市")
        
        print(f"\n🚀 正在创建项目《{novel_name}》...\n")
        create_novel_project(novel_name, genre)
        
        print("\n" + "=" * 60)
        print("✅ 项目创建完成！下一步:")
        print("=" * 60)
        print(f"""
1. 开始创作小说:
   编辑文件：/mnt/e/hermes-workspace/video_AI/01_novels/{novel_name}/novel.md
   
   或者告诉我："帮我写《{novel_name}》的小说大纲"

2. 生成脚本:
   python /mnt/e/hermes-workspace/video_AI/06_scripts/project_manager.py list

3. 生成提示词:
   python /mnt/e/hermes-workspace/video_AI/06_scripts/prompt_optimizer.py -s S01E01_xxx -n "{novel_name}"

4. 查看进度:
   python /mnt/e/hermes-workspace/video_AI/06_scripts/progress_tracker.py
""")
    
    elif choice == "2":
        print()
        list_projects()
    
    elif choice == "3":
        print("\n👋 再见！")
    
    else:
        print("\n❌ 无效选项")


if __name__ == "__main__":
    main()
