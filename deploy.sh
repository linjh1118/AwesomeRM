#!/bin/bash

# AwesomeRM GitHub Pages 部署脚本
# 适用于 macOS 系统

echo "🚀 开始部署 AwesomeRM 到 GitHub Pages..."

# 检查是否在正确的目录
if [ ! -f "index.html" ]; then
    echo "❌ 错误：请在项目根目录运行此脚本"
    exit 1
fi

# 初始化 git 仓库（如果还没有的话）
if [ ! -d ".git" ]; then
    echo "📝 初始化 Git 仓库..."
    git init
    git branch -M main
fi

# 添加所有文件
echo "📦 添加文件到 Git..."
git add .

# 提交更改
echo "💾 提交更改..."
read -p "请输入提交信息 (默认: Update AwesomeRM website): " commit_message
commit_message=${commit_message:-"Update AwesomeRM website"}
git commit -m "$commit_message"

# 检查是否已经设置了远程仓库
if ! git remote | grep -q "origin"; then
    echo "🔗 添加远程仓库..."
    git remote add origin https://github.com/linjh1118/AwesomeRM.git
fi

# 推送到 GitHub
echo "🚀 推送到 GitHub..."
git push -u origin main

echo "✅ 部署完成！"
echo "🌐 您的网站将在几分钟内在以下地址可用："
echo "   https://linjh1118.github.io/AwesomeRM"
echo ""
echo "📋 下一步："
echo "1. 在 GitHub 上进入仓库设置 (Settings)"
echo "2. 点击左侧的 'Pages'"
echo "3. 在 'Source' 部分选择 'Deploy from a branch'"
echo "4. 选择 'main' 分支和 '/ (root)' 目录"
echo "5. 点击 'Save'"
echo ""
echo "🎉 享受您的新网站吧！" 