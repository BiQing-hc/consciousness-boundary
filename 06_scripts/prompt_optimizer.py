#!/usr/bin/env python3
"""
提示词优化器 - 将脚本中的画面描述转换为 AI 视频生成工具可用的提示词
支持：即梦、可灵、Runway、Pika、Stable Video Diffusion
"""

import json
import re
from pathlib import Path
from typing import List, Dict

# 项目根目录
PROJECT_ROOT = Path("/mnt/e/hermes-workspace/video_AI")

# 风格预设
STYLE_PRESETS = {
    "都市": {
        "style": "modern urban, realistic, cinematic lighting, high detail, 8k",
        "negative": "cartoon, anime, low quality, blurry, deformed",
    },
    "玄幻": {
        "style": "fantasy, magical, ethereal, dramatic lighting, epic, detailed",
        "negative": "modern, realistic, plain, boring",
    },
    "科幻": {
        "style": "sci-fi, futuristic, neon, cyberpunk, high-tech, detailed",
        "negative": "ancient, traditional, low quality",
    },
    "言情": {
        "style": "romantic, soft lighting, warm tones, dreamy, cinematic",
        "negative": "dark, harsh, cold, violent",
    },
    "悬疑": {
        "style": "mysterious, dark atmosphere, dramatic shadows, moody, cinematic",
        "negative": "bright, cheerful, cartoon, low quality",
    },
}

# 镜头类型预设
SHOT_TYPES = {
    "特写": "extreme close-up, detailed facial expression",
    "近景": "close-up shot",
    "中景": "medium shot",
    "全景": "full body shot, wide angle",
    "远景": "establishing shot, wide view",
    "俯拍": "overhead shot, bird's eye view",
    "仰拍": "low angle shot",
}

# 平台比例
ASPECT_RATIOS = {
    "抖音": "9:16",
    "B 站": "16:9",
}


def extract_scenes_from_script(script_path: Path) -> List[Dict]:
    """
    从脚本文件中提取场景信息
    
    Args:
        script_path: 脚本文件路径
    
    Returns:
        场景列表
    """
    if not script_path.exists():
        print(f"❌ 文件不存在：{script_path}")
        return []
    
    content = script_path.read_text(encoding="utf-8")
    scenes = []
    
    # 简单解析：查找表格行
    lines = content.split("\n")
    current_scene = None
    
    for line in lines:
        # 检测场景标题
        if line.startswith("### 场景"):
            match = re.search(r"场景 (\d+):\s*(.+)", line)
            if match:
                current_scene = {
                    "scene_num": match.group(1),
                    "scene_name": match.group(2).strip(),
                    "shots": []
                }
                scenes.append(current_scene)
        
        # 检测镜头行 (表格格式)
        elif current_scene and "|" in line and "-" not in line:
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if len(parts) >= 4:
                shot = {
                    "shot_id": parts[0] if len(parts) > 0 else "",
                    "description": parts[1] if len(parts) > 1 else "",
                    "dialogue": parts[2] if len(parts) > 2 else "",
                    "duration": parts[3] if len(parts) > 3 else "5s",
                }
                current_scene["shots"].append(shot)
    
    return scenes


def optimize_prompt(
    description: str,
    genre: str = "都市",
    shot_type: str = "",
    platform: str = "抖音"
) -> Dict[str, str]:
    """
    优化提示词
    
    Args:
        description: 原始画面描述
        genre: 小说类型
        shot_type: 镜头类型
        platform: 目标平台
    
    Returns:
        包含中英文提示词的字典
    """
    # 基础风格
    style = STYLE_PRESETS.get(genre, STYLE_PRESETS["都市"])
    
    # 构建英文提示词
    prompt_parts = []
    
    # 添加镜头类型
    if shot_type and shot_type in SHOT_TYPES:
        prompt_parts.append(SHOT_TYPES[shot_type])
    
    # 添加画面描述 (简单翻译)
    if description:
        prompt_parts.append(description)  # 实际使用中可以用翻译 API
    
    # 添加风格
    prompt_parts.append(style["style"])
    
    # 添加平台比例
    aspect = ASPECT_RATIOS.get(platform, "9:16")
    prompt_parts.append(f"aspect ratio {aspect}")
    
    # 组合英文提示词
    en_prompt = ", ".join(filter(None, prompt_parts))
    en_prompt += f", --no {style['negative']}"
    
    # 中文提示词 (用于即梦/可灵)
    cn_prompt = description
    if shot_type:
        cn_prompt = f"{shot_type}，{cn_prompt}"
    cn_prompt += f"，{genre}风格，电影感，高质量"
    if platform == "抖音":
        cn_prompt += "，竖屏 9:16"
    else:
        cn_prompt += "，横屏 16:9"
    
    return {
        "cn": cn_prompt,
        "en": en_prompt,
        "negative": style["negative"],
        "aspect_ratio": aspect,
    }


def process_script(
    script_name: str,
    novel_name: str,
    genre: str = "都市",
    platform: str = "抖音"
) -> Path:
    """
    处理脚本文件，生成提示词 JSON
    
    Args:
        script_name: 脚本文件名 (不含.md)
        novel_name: 小说名称
        genre: 小说类型
        platform: 目标平台
    
    Returns:
        输出的 JSON 文件路径
    """
    script_path = PROJECT_ROOT / "02_scripts" / novel_name / f"{script_name}.md"
    output_dir = PROJECT_ROOT / "06_scripts" / novel_name
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{script_name}_prompts.json"
    
    # 提取场景
    scenes = extract_scenes_from_script(script_path)
    if not scenes:
        print(f"⚠️  未找到场景信息：{script_path}")
        return None
    
    # 生成提示词
    result = {
        "meta": {
            "script": script_name,
            "novel": novel_name,
            "genre": genre,
            "platform": platform,
            "generated": __import__("datetime").datetime.now().isoformat(),
        },
        "scenes": []
    }
    
    for scene in scenes:
        scene_data = {
            "scene_num": scene["scene_num"],
            "scene_name": scene["scene_name"],
            "shots": []
        }
        
        for shot in scene["shots"]:
            # 从镜头 ID 推测镜头类型
            shot_type = ""
            if "特写" in shot["description"]:
                shot_type = "特写"
            elif "全景" in shot["description"]:
                shot_type = "全景"
            
            prompts = optimize_prompt(
                shot["description"],
                genre,
                shot_type,
                platform
            )
            
            shot_data = {
                "shot_id": shot["shot_id"],
                "description": shot["description"],
                "dialogue": shot["dialogue"],
                "duration": shot["duration"],
                "prompts": prompts,
            }
            scene_data["shots"].append(shot_data)
        
        result["scenes"].append(scene_data)
    
    # 保存 JSON
    output_file.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    
    print(f"✓ 提示词生成完成：{output_file}")
    print(f"  场景数：{len(scenes)}")
    total_shots = sum(len(s["shots"]) for s in scenes)
    print(f"  镜头数：{total_shots}")
    
    return output_file


def main():
    import argparse
    parser = argparse.ArgumentParser(description="提示词优化器")
    parser.add_argument("--script", "-s", required=True, help="脚本文件名 (不含.md)")
    parser.add_argument("--novel", "-n", required=True, help="小说名称")
    parser.add_argument("--genre", "-g", default="都市", help="小说类型")
    parser.add_argument("--platform", "-p", default="抖音", choices=["抖音", "B 站"], help="目标平台")
    
    args = parser.parse_args()
    
    process_script(args.script, args.novel, args.genre, args.platform)


if __name__ == "__main__":
    main()
