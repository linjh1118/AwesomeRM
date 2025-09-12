# AwesomeRM: 奖励模型综述

> 系统性回顾奖励模型的用处、训练和挑战

## 🌐 在线访问

访问网址：https://linjh1118.github.io/AwesomeRM

## 📖 项目概述

本项目致力于提供奖励模型（Reward Models）领域的全面综述。随着RLHF (Reinforcement Learning from Human Feedback)和test-time scaling等技术的快速发展，奖励模型已成为现代AI系统的核心组件。

### 综述内容

本综述从三个维度深入分析奖励模型：

1. **奖励模型的用处** - 分析其在Test-time Scaling、强化学习、数据清洗等方面的应用
2. **奖励模型的训练** - 梳理训练方法和发展历程
3. **挑战与评估** - 分析面临的关键挑战和评估方法

## 🚀 GitHub Pages 部署步骤

### 方法一：在现有个人账号下创建项目页面

1. **创建仓库**
   ```bash
   # 在GitHub上创建名为 AwesomeRM 的公开仓库
   ```

2. **推送代码**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AwesomeRM survey website"
   git branch -M main
   git remote add origin https://github.com/linjh1118/AwesomeRM.git
   git push -u origin main
   ```

3. **配置GitHub Pages**
   - 进入仓库的 Settings → Pages
   - Source 选择 "Deploy from a branch"
   - Branch 选择 "main"
   - 根目录选择 "/ (root)"
   - 点击 Save

4. **访问网站**
   - 网址将是：`https://linjh1118.github.io/AwesomeRM`
   - 通常需要几分钟时间生效

### 自定义域名（可选）

如果您有自定义域名，可以在 Pages 设置中添加：
1. 在 "Custom domain" 中输入您的域名
2. 确保DNS设置正确指向GitHub Pages

## 🛠️ 本地开发

如需本地预览和开发：

```bash
# 克隆仓库
git clone https://github.com/linjh1118/AwesomeRM.git
cd AwesomeRM

# 使用简单HTTP服务器预览
python -m http.server 8000
# 或使用Node.js
npx serve .

# 访问 http://localhost:8000
```

## 📁 项目结构

```
AwesomeRM/
├── index.html              # 主页面
├── survey/                 # 综述文档
│   ├── readme.md
│   └── feishu_notes/       # 飞书笔记链接
├── tools/                  # 调研工具
│   └── survey_agent/       # AI调研工具
├── reference_project/      # 参考项目
└── task/                   # 任务说明
```

## 🤝 贡献指南

欢迎研究者贡献：
- 新的论文和研究
- 工具改进建议
- 文档完善

请通过 GitHub Issues 或 Pull Requests 参与贡献。

## 📧 联系方式

- GitHub Issues: https://github.com/linjh1118/AwesomeRM/issues
- 个人主页: https://linjh1118.github.io

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

感谢所有为奖励模型与强化学习研究做出贡献的研究者和开发者。 
