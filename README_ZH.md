# 📚 AwesomeRM: A Survey of Reward Models for LLM

> **"Good Teachers, Better Students"** - 奖励模型领域的系统性综述

[![arXiv](https://img.shields.io/badge/arXiv-Coming_Soon-b31b1b.svg)](https://arxiv.org/)
[![Website](https://img.shields.io/badge/Website-Live-green)](https://linjh1118.github.io/AwesomeRM)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🌟 亮点

- 📖 **285+ 篇论文** 系统整理（2017-2025）
- 🎯 **29 个评估基准** 涵盖输出质量、人类偏好、过程质量
- 🗓️ **发展时间线** 追踪 RM 领域关键里程碑
- 🔗 **配套网站** [https://linjh1118.github.io/AwesomeRM](https://linjh1118.github.io/AwesomeRM)

---

## 📑 目录

- [核心概念](#核心概念)
- [RM 分类](#rm-分类)
  - [判别式 RM](#判别式-rm)
  - [生成式 RM](#生成式-rm)
  - [隐式 RM](#隐式-rm)
- [应用场景](#应用场景)
  - [数据处理](#数据处理)
  - [强化学习训练](#强化学习训练)
  - [测试时扩展](#测试时扩展)
- [评估基准](#评估基准)
- [里程碑模型](#里程碑模型)
- [挑战与未来](#挑战与未来)
- [引用](#引用)
- [贡献指南](#贡献指南)

---

## 核心概念

**奖励模型（Reward Model, RM）** 是一种将输入-输出对映射到标量奖励信号的函数：

```
r = R_ψ(x, y)
```

其中：
- `x`: 输入提示（prompt）
- `y`: 模型生成的输出
- `r`: 奖励分数（标量）
- `ψ`: 模型参数

奖励模型在 LLM 的全生命周期中扮演"教师"角色，通过提供反馈信号指导模型持续改进。

### 三大范式

| 类型 | 描述 | 代表模型 |
|------|------|----------|
| **判别式 RM** | 学习显式的奖励函数（分类/排序/回归） | ImageReward, VisionReward, PairRM |
| **生成式 RM** | 通过生成过程隐式建模奖励 | GenRM, Self-Rewarding, Auto-J |
| **隐式 RM** | 利用 LLM 内部状态或无训练方法 | Co-Reward, 基于概率的方法 |

---

## RM 分类

### 判别式 RM

判别式奖励模型通过学习显式的评分函数来评估输出质量。

#### 🔹 分类方法

将偏好判断转化为分类问题（好/坏、胜/负）。

**代表论文**:
- **PairRM** - 使用成对分类训练 RM
- **VisionReward** - 细粒度多维度视觉偏好学习
- **HelpSteer** 系列 - 多属性标注的奖励模型

#### 🔹 排序方法

学习比较函数，对多个候选输出进行排序。

**代表论文**:
- **ImageReward** - 文生图偏好学习的里程碑工作
- **InternLM2** - 大规模多任务奖励排序
- **LLaVA-Critic** - 多模态输出评估

#### 🔹 回归方法

直接预测连续的奖励分数。

**代表论文**:
- **HelpSteer2** - 5维属性回归（helpfulness, correctness, coherence, complexity, verbosity）
- **Nemotron** 系列 - NVIDIA 的奖励回归模型
- **PickScore** - 文生图质量评分

#### 🔹 模型集成

结合多个奖励模型的输出。

**代表论文**:
- **WARM (Weight Averaged Reward Models)** - Gemma 2 使用的集成方法
- **MetaMetrics** - 元学习集成多个 RM

---

### 生成式 RM

生成式奖励模型通过生成过程隐式建模奖励信号。

#### 🔹 监督微调 (SFT)

使用标注数据训练生成式评估模型。

**代表论文**:
- **GenRM (DeepMind)** - 首个大规模生成式 RM
- **Auto-J** - 自动化判断模型
- **JudgeLM** - 针对 LLM 判断的专用模型

#### 🔹 偏好优化

通过偏好对齐训练生成式 RM。

**代表论文**:
- **Self-Rewarding Language Models** - 模型自我生成奖励
- **Meta-Rewarding** - 元层级的奖励生成
- **LLM-as-a-Judge** 系列 - LLM 作为评判者

---

### 隐式 RM

隐式奖励模型不需要显式训练奖励函数。

#### 🔹 内在奖励

利用 LLM 的隐藏状态或注意力模式。

**代表论文**:
- **Co-Reward** - 利用对比学习提取内在奖励
- **Generalist RM** - 通用化的隐式奖励

#### 🔹 无训练方法

基于规则、概率或启发式的奖励。

**代表论文**:
- **基于困惑度的奖励** - 使用 LLM 的生成概率
- **基于规则的验证** - 针对数学、代码的形式化验证

---

## 应用场景

### 数据处理

奖励模型在数据预处理阶段用于选择和标注高质量训练数据。

#### 🔸 数据选择

**点式打分（Pointwise）**:
- **MoDS (Model-based Data Selection)** - 基于 RM 的数据筛选
- **Quality Filtering** - 质量过滤管道

**成对打分（Pairwise）**:
- **RIP (Reward-ranked Instruction Pairs)** - 奖励排序的指令对
- **Preference-based Sampling** - 基于偏好的采样

#### 🔸 数据标注

**特征导向（Feature-oriented）**:
- 多维度属性标注（HelpSteer 风格）
- 细粒度特征评分

**指导导向（Guidance-oriented）**:
- 生成改进建议
- 标注错误原因

#### 🔸 主动采样

**不确定性驱动**:
- 选择模型不确定的样本
- 基于 RM 分歧的采样

---

### 强化学习训练

奖励模型在 RLHF/GRPO 训练中提供核心反馈信号。

#### 🔸 单模态应用

**偏好对齐**:
- InstructGPT - 开创性的 RLHF 应用
- GPT-4 - 集成多任务 RM 的对齐管线
- Claude 系列 - Constitutional AI + RM

**推理验证**:
- **Math-Shepherd** - 数学推理的过程奖励
- **DeepSeekMath** 系列 - 自验证数学推理
- **WizardMath** - 强化学习驱动的数学推理

#### 🔸 多模态应用

**多模态理解**:
- **CapRL** - Caption 生成的强化学习
- **Safe RLHF-V** - 安全对齐的多模态 RM
- **LLaVA-RLHF** - 视觉-语言对齐

**多模态生成**:
- **文生图（Text-to-Image）**: ImageReward, HPS v2/v3, PickScore
- **文生视频（Text-to-Video）**: VideoRM, T2V-Reward
- **音频生成**: DanceGRPO (舞蹈音乐生成)

---

### 测试时扩展 (Test-Time Scaling)

奖励模型在推理阶段指导生成和选择。

#### 🔸 结果导向过滤

**Best-of-N 采样**:
- 生成 N 个候选，选择 RM 分数最高的
- 用于 GPT-4、Gemma 3、Qwen 3 等模型

**树搜索 + 奖励**:
- **MCTS with RM** - 蒙特卡洛树搜索 + 奖励引导
- **Beam Search with RM** - 束搜索 + 奖励剪枝

#### 🔸 过程导向指导

**思维链（Chain of Thought）**:
- **Process Reward-guided CoT** - 过程奖励引导的推理
- **Step-level RM** - 步级奖励模型

**自我纠正（Self-Correction）**:
- **RM-guided Refinement** - 奖励引导的迭代改进
- **Multi-round Editing** - 多轮编辑优化

---

## 评估基准

### 📊 输出质量评估 (16个)

| 名称 | 领域 | 规模 | 描述 |
|------|------|------|------|
| **ViLBench** | 视觉-语言 | 500+ | 过程奖励建模套件 |
| **VLRMBench** | 视觉-语言 | 12,000+ | 数学推理、幻觉检测 |
| **Multimodal RewardBench** | 多模态 | 5,211 三元组 | 专家标注偏好 |
| **VL-RewardBench** | 视觉-语言 | 1,250 偏好对 | 挑战性偏好对 |
| **MJ-Bench** | 文生图 | - | 对齐、安全、质量、偏差 |
| **MLLM-as-a-Judge** | 多模态 | - | 多模态判断基准 |
| **Libra Bench** | 数学 | 3,740 样本 | 竞赛级数学问题 |
| **AceMath-RewardBench** | 数学 | 7 个基准 | rm@8 评估 |
| **RewardMATH** | 数学 | MATH500 | 鲁棒性评估 |
| **EvoCodeBench** | 代码 | 10 个领域 | 真实编程领域 |
| **BigCodeBench** | 代码 | 1,140 任务 | 实用编程任务 |
| **DevEval** | 代码 | 1,874 任务 | 仓库级任务 |
| **LiveCodeBench** | 代码 | - | 时间戳防污染 |
| **Med-RewardBench** | 医疗 | 1,026 病例 | 多模态医疗案例 |
| **VerifyBench** | 通用 | 4,000+ | 验证基准（含Hard） |
| **JudgeBench** | 通用 | - | LLM判断评估 |

### 📊 人类偏好对齐 (8个)

| 名称 | 领域 | 规模 | 描述 |
|------|------|------|------|
| **RewardBench** | 通用 | - | 对话、推理、安全 |
| **RewardBench 2** | 通用 | 6 个领域 | 扩展版本 |
| **RAG-RewardBench** | RAG | 1,485 偏好对 | RAG场景偏好 |
| **PPE** | 通用 | - | RLHF性能预测 |
| **RMB** | 通用 | 49+ 场景 | 真实场景基准 |
| **M-RewardBench** | 多语言 | 23 语言, 2,870对 | 多语言偏好 |
| **RM-Bench** | 通用 | - | 风格偏差测试 |
| **OR-Bench** | 安全 | 80,000 样本 | 过度拒绝检测 |

### 📊 过程质量评估 (5个)

| 名称 | 领域 | 规模 | 描述 |
|------|------|------|------|
| **Socratic-PRMBench** | 推理 | 2,995路径, 6模式 | 苏格拉底式推理 |
| **PRMBench** | 推理 | 6,216问题, 83K步 | 步级标注基准 |
| **ProcessBench** | 数学 | 3,400 问题 | 竞赛数学 |
| **Agent-RewardBench** | Agent | 7 个场景 | 多模态Agent |
| **VisualProcessBench** | 多模态 | 2,866 案例 | 多模态推理 |

---

## 里程碑模型

### 🗓️ 发展时间线

| 年份 | 模型/事件 | 关键特性 | 论文 |
|------|----------|---------|------|
| **2017** | RLHF 基础 (Christiano et al.) | 深度强化学习+人类偏好 | [NeurIPS 2017](https://arxiv.org/abs/1706.03741) |
| **2019** | GPT-2 + Human Preferences | 语言模型微调 | [arXiv:1909.08593](https://arxiv.org/abs/1909.08593) |
| **2020** | Learning to Summarize | 摘要任务RLHF | [NeurIPS 2020](https://arxiv.org/abs/2009.01325) |
| **2022** | InstructGPT | 指令遵循 | [NeurIPS 2022](https://arxiv.org/abs/2203.02155) |
| **2023** | **GPT-4** | 集成RM管线 | [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) |
| **2023** | **ImageReward** | 文生图偏好学习 | [NeurIPS 2023](https://arxiv.org/abs/2304.05977) |
| **2023** | **Math-Shepherd** | 无人工标注数学验证 | [arXiv:2312.08935](https://arxiv.org/abs/2312.08935) |
| **2024** | **Gemma 2** | WARM权重平均RM | arXiv |
| **2024** | **VisionReward** | 细粒度多维度偏好 | [arXiv:2412.21059](https://arxiv.org/abs/2412.21059) |
| **2024** | **Self-Rewarding LMs** | 自奖励语言模型 | [ICML 2024](https://arxiv.org/abs/2401.10020) |
| **2025** | **DeepSeekMath-V2** | 自验证数学推理 | [arXiv:2511.22570](https://arxiv.org/abs/2511.22570) |
| **2025** | **Gemma 3** | 多任务RM系统 | [arXiv:2503.19786](https://arxiv.org/abs/2503.19786) |
| **2025** | **Qwen 3** | 20+任务奖励系统 | [arXiv:2505.09388](https://arxiv.org/abs/2505.09388) |

---

## 挑战与未来

### 🚧 当前挑战

1. **Reward Hacking（奖励黑客）**
   - 模型学会"欺骗"奖励函数
   - 过度优化导致输出退化
   - 需要更鲁棒的奖励设计

2. **长文本遗忘与评估不一致**
   - 长上下文中的偏好建模困难
   - 不同位置的评估不一致
   - 需要层级化的奖励建模

3. **生成式 RM 的可扩展性限制**
   - 推理成本高
   - 生成式评估速度慢
   - 需要更高效的架构

4. **标量奖励信号的信息贫瘠**
   - 单一分数无法捕捉多维偏好
   - 难以提供可解释的反馈
   - 需要结构化的奖励表示

5. **复杂推理的过程监督**
   - 步级标注成本高
   - 推理路径多样性大
   - 需要自动化的过程奖励

6. **多模态对齐的复杂性**
   - 跨模态偏好难以定义
   - 细粒度对齐困难
   - 需要模态特定的奖励设计

### 🔮 未来方向

1. **自适应奖励建模** - 根据任务动态调整奖励函数
2. **可解释的奖励信号** - 提供人类可理解的反馈
3. **多目标奖励优化** - 平衡多维偏好（质量、安全、多样性）
4. **主动学习与在线适应** - 持续从交互中学习偏好
5. **跨领域迁移** - 通用化的奖励表示

---

## 引用

如果本项目对你的研究有帮助，请引用我们的论文：

```bibtex
@article{awesomerm2025,
  title={Good Teachers, Better Students: A Survey of Reward Models for LLM},
  author={[作者列表]},
  journal={arXiv preprint arXiv:XXXX.XXXXX},
  year={2025}
}
```

---

## 贡献指南

我们欢迎社区贡献！如果你想添加论文、纠正错误或改进内容：

1. **Fork 本仓库**
2. **创建新分支** (`git checkout -b feature/your-contribution`)
3. **提交修改** (`git commit -m 'Add some papers'`)
4. **推送到分支** (`git push origin feature/your-contribution`)
5. **创建 Pull Request**

### 添加论文的格式

请按照以下格式在相应分类下添加论文：

```markdown
- **[论文标题](arXiv链接)** - 简短描述（1-2句话）
  - 作者, 会议/期刊, 年份
  - 关键贡献: [列出1-3个要点]
  - 代码: [GitHub链接（如果有）]
```

---

## 📧 联系我们

- **问题反馈**: [GitHub Issues](https://github.com/linjh1118/AwesomeRM/issues)
- **邮箱**: [联系邮箱]
- **项目网站**: [https://linjh1118.github.io/AwesomeRM](https://linjh1118.github.io/AwesomeRM)

---

## 📜 许可证

本项目采用 [MIT License](LICENSE) 开源。

---

## 🙏 致谢

感谢所有为奖励模型领域做出贡献的研究者和开发者。特别感谢：

- OpenAI, Anthropic, Google DeepMind 在 RLHF 领域的开创性工作
- 所有开源基准和数据集的贡献者
- 社区反馈和建议

---

<p align="center">
  <b>⭐ 如果本项目对你有帮助，请给我们一个 Star！⭐</b>
</p>

<p align="center">
  Made with ❤️ by the AwesomeRM Team
</p>
