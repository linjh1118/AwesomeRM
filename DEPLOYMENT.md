# 🚀 AwesomeRM 部署和测试指南

## ✅ 项目完成情况

### 已完成的文件

```
work_rm/io_page/AwesomeRM/
├── README.md                    ✅ GitHub 仓库主页 (13KB)
├── index.html                   ✅ 项目网站主页 (9.3KB)
├── assets/
│   ├── css/
│   │   └── style.css           ✅ 现代科技风样式 (13KB)
│   ├── js/
│   │   ├── papers.json         ✅ 285 篇论文数据 (109KB)
│   │   ├── benchmarks.js       ✅ 29 个基准数据 (7.3KB)
│   │   └── main.js             ✅ 交互功能脚本 (9.3KB)
│   └── images/
│       ├── flowchart.png       ✅ 应用流程图
│       └── timeline.pdf        ✅ 发展时间线
└── deploy.sh                    ⚠️  需要更新 Git 配置
```

---

## 🎯 功能特性

### 1. GitHub README.md
- ✅ 285+ 篇论文分类整理
- ✅ 29 个 Benchmark 对比表
- ✅ 里程碑时间线（2017-2025）
- ✅ 完整的分类体系（判别式/生成式/隐式 RM）
- ✅ 应用场景详解（数据处理/训练/推理）
- ✅ 挑战与未来方向

### 2. 项目网站（index.html）
- ✅ 现代科技风设计（紫蓝渐变主题）
- ✅ 响应式布局（移动端适配）
- ✅ 可搜索的论文数据库（实时搜索）
- ✅ 多维度筛选（类型/领域/年份）
- ✅ Benchmark 对比表（Tab 切换）
- ✅ 可视化图表嵌入
- ✅ 平滑滚动和动画效果

### 3. 交互功能
- ✅ 实时搜索（防抖优化）
- ✅ 多条件筛选（类别、领域、年份）
- ✅ 动态渲染（285 篇论文）
- ✅ Tab 切换（3 类 Benchmark）
- ✅ 响应式导航栏
- ✅ 平滑滚动锚点

---

## 🧪 本地测试

### 方法一：Python HTTP 服务器
```bash
cd /mnt/bn/med-mllm-lfv2/linjh/project/learn/idke/miro/work_rm/io_page/AwesomeRM
python3 -m http.server 8000
```
然后访问: `http://localhost:8000`

### 方法二：Node.js serve
```bash
npx serve .
```

### 方法三：VS Code Live Server
1. 安装 Live Server 扩展
2. 右键 index.html → "Open with Live Server"

---

## 📤 部署到 GitHub Pages

### Step 1: 初始化 Git 仓库
```bash
cd /mnt/bn/med-mllm-lfv2/linjh/project/learn/idke/miro/work_rm/io_page/AwesomeRM
git init
git add .
git commit -m "Initial commit: AwesomeRM website with 285 papers"
```

### Step 2: 创建 GitHub 仓库
1. 访问 https://github.com/new
2. 仓库名: `AwesomeRM`
3. 类型: Public
4. 不要初始化 README（已有）

### Step 3: 推送代码
```bash
git branch -M main
git remote add origin https://github.com/linjh1118/AwesomeRM.git
git push -u origin main
```

### Step 4: 配置 GitHub Pages
1. 进入仓库 Settings → Pages
2. Source: Deploy from a branch
3. Branch: `main` / `/ (root)`
4. 点击 Save
5. 等待 2-3 分钟生效

### Step 5: 访问网站
URL: `https://linjh1118.github.io/AwesomeRM`

---

## 🔧 可选优化

### 1. 添加 PDF 转 PNG（如需要）
如果浏览器不支持 PDF 嵌入，可以将 timeline.pdf 转为图片：

```bash
# 安装依赖
pip install pdf2image pillow

# 运行转换脚本
python3 convert_pdfs.py
```

然后修改 `index.html` 第 126 行：
```html
<!-- 将 -->
<embed src="assets/images/timeline.pdf" ...>
<!-- 改为 -->
<img src="assets/images/timeline.png" alt="RM Timeline">
```

### 2. 自定义域名
在仓库根目录创建 `CNAME` 文件：
```bash
echo "yourdomain.com" > CNAME
git add CNAME
git commit -m "Add custom domain"
git push
```

### 3. 添加网站图标
在根目录添加 `favicon.ico` 文件。

---

## 📊 数据统计

- **论文总数**: 285 篇
- **分类统计**:
  - 判别式 RM: 6 篇
  - 生成式 RM: 7 篇
  - 一般 RM: 112 篇
  - 其他: 160 篇
- **领域统计**:
  - 数学推理: 46 篇
  - 代码生成: 11 篇
  - 多模态: 69 篇
  - Agent: 10 篇
- **Benchmark 总数**: 29 个
  - 输出质量评估: 16 个
  - 人类偏好对齐: 8 个
  - 过程质量评估: 5 个

---

## 🐛 常见问题

### Q: 论文数据没有显示？
A: 检查浏览器控制台是否有 CORS 错误。需要通过 HTTP 服务器访问，不能直接打开 HTML 文件。

### Q: PDF 显示不出来？
A: 某些浏览器不支持 PDF 嵌入。解决方法：
1. 使用 Chrome/Edge 浏览器
2. 或转换 PDF 为 PNG 图片

### Q: 样式显示异常？
A: 检查文件路径是否正确。确保 `assets/css/style.css` 存在。

### Q: 搜索/筛选不工作？
A: 检查浏览器控制台是否有 JavaScript 错误。确保 `assets/js/main.js` 和 `papers.json` 都已正确加载。

---

## 📝 后续更新

### 添加新论文
1. 编辑 `work_rm/paper/ref.bib` 或 `new_ref.bib`
2. 运行提取脚本:
   ```bash
   python3 extract_papers.py
   ```
3. 提交更新:
   ```bash
   git add assets/js/papers.json
   git commit -m "Update papers database"
   git push
   ```

### 更新 README
直接编辑 `README.md`，按照现有格式添加内容。

---

## 🎉 完成检查清单

- [x] README.md 编写完成
- [x] index.html 页面结构完成
- [x] CSS 样式（现代科技风）
- [x] JavaScript 交互功能
- [x] 论文数据提取（285 篇）
- [x] Benchmark 数据整理（29 个）
- [x] 图表文件准备
- [ ] 本地测试通过
- [ ] 部署到 GitHub Pages
- [ ] 验证在线访问

---

## 🙏 致谢

本项目基于 work_rm/paper/section 中的论文综述内容构建。

如有问题，请提交 GitHub Issue。

---

<p align="center">
  Made with ❤️ by Claude Code
</p>
