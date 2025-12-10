#!/usr/bin/env python3
"""
将 PDF 图表转换为 PNG 格式
"""
import os
from pdf2image import convert_from_path
from PIL import Image

# 设置路径
BASE_DIR = "/mnt/bn/med-mllm-lfv2/linjh/project/learn/idke/miro/work_rm"
FIGURE_DIR = os.path.join(BASE_DIR, "paper/figure")
OUTPUT_DIR = os.path.join(BASE_DIR, "io_page/AwesomeRM/assets/images")

# 确保输出目录存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 需要转换的文件映射
pdf_files = {
    "Timeline_MileStoneRM.pdf": "timeline.png",
    "Flowchart_Applciation.pdf": "flowchart.png",
}

print("开始转换 PDF 文件...")

for pdf_name, png_name in pdf_files.items():
    pdf_path = os.path.join(FIGURE_DIR, pdf_name)
    output_path = os.path.join(OUTPUT_DIR, png_name)

    if not os.path.exists(pdf_path):
        print(f"⚠️  文件不存在: {pdf_path}")
        continue

    try:
        print(f"正在转换: {pdf_name} → {png_name}")

        # 转换 PDF 为图像（高分辨率 300 DPI）
        images = convert_from_path(pdf_path, dpi=300)

        if images:
            # 保存第一页
            images[0].save(output_path, 'PNG', optimize=True, quality=95)
            print(f"✅ 成功: {output_path}")
        else:
            print(f"❌ 转换失败: {pdf_name}")

    except Exception as e:
        print(f"❌ 错误处理 {pdf_name}: {e}")

# 复制已有的 PNG 文件
flowchart_png = os.path.join(FIGURE_DIR, "Flowchart_Applciation.png")
if os.path.exists(flowchart_png):
    from shutil import copy2
    copy2(flowchart_png, os.path.join(OUTPUT_DIR, "flowchart.png"))
    print(f"✅ 复制: Flowchart_Applciation.png")

print("\n转换完成！")
print(f"输出目录: {OUTPUT_DIR}")
