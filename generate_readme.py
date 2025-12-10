#!/usr/bin/env python3
"""
生成详细的 README.md（英文版），罗列所有文献
"""
import json
import os

# 读取论文数据
PAPERS_FILE = "assets/js/papers.json"
OUTPUT_FILE = "README.md"

with open(PAPERS_FILE, 'r', encoding='utf-8') as f:
    papers = json.load(f)

print(f"加载了 {len(papers)} 篇论文")

# 按类别和领域分组
categorized = {
    'discriminative': [],
    'generative': [],
    'implicit': [],
    'general': [],
    'other': []
}

domain_grouped = {
    'math': [],
    'code': [],
    'multimodal': [],
    'agent': [],
    'medical': [],
    'general': []
}

for paper in papers:
    # 按类别分组
    for cat in paper['categories']:
        if cat in categorized:
            categorized[cat].append(paper)

    # 按领域分组
    for domain in paper['domains']:
        if domain in domain_grouped:
            domain_grouped[domain].append(paper)

# 生成 Markdown
def format_paper(paper):
    """格式化单篇论文"""
    title = paper['title']
    authors = paper['authors']
    year = paper['year']
    venue = paper.get('venue', '')
    arxiv = paper.get('arxiv', '')
    url = paper.get('url', '')

    # 构建链接
    if arxiv:
        link = f"https://arxiv.org/abs/{arxiv}"
        venue_str = f"arXiv:{arxiv}"
    elif url:
        link = url
        venue_str = venue if venue else "Paper"
    else:
        link = None
        venue_str = venue if venue else ""

    # 构建输出
    if link:
        return f"- **[{title}]({link})** - {authors}, {year}. {venue_str}"
    else:
        return f"- **{title}** - {authors}, {year}. {venue_str}"

# 开始生成 README
readme_content = """# 📚 AwesomeRM: A Survey of Reward Models for LLM

> **"Good Teachers, Better Students"** - A Comprehensive Survey of Reward Models

[中文版](./README_ZH.md) | English

[![arXiv](https://img.shields.io/badge/arXiv-Coming_Soon-b31b1b.svg)](https://arxiv.org/)
[![Website](https://img.shields.io/badge/Website-Live-green)](https://linjh1118.github.io/AwesomeRM)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🌟 Highlights

- 📖 **285+ Papers** systematically organized (2017-2025)
- 🎯 **29 Evaluation Benchmarks** covering output quality, human preferences, and process quality
- 🗓️ **Development Timeline** tracking key milestones in the RM field
- 🔗 **Companion Website** [https://linjh1118.github.io/AwesomeRM](https://linjh1118.github.io/AwesomeRM)

---

## 📑 Table of Contents

- [Core Concepts](#core-concepts)
- [RM Taxonomy](#rm-taxonomy)
  - [Discriminative RM](#discriminative-rm)
  - [Generative RM](#generative-rm)
  - [Implicit RM](#implicit-rm)
- [Application Scenarios](#application-scenarios)
  - [Data Processing](#data-processing)
  - [RL Training](#rl-training)
  - [Test-Time Scaling](#test-time-scaling)
- [Evaluation Benchmarks](#evaluation-benchmarks)
- [Milestone Models](#milestone-models)
- [Challenges and Future](#challenges-and-future)
- [Complete Paper List](#complete-paper-list)
- [Citation](#citation)
- [Contributing](#contributing)

---

## Core Concepts

**Reward Model (RM)** is a function that maps input-output pairs to scalar reward signals:

```
r = R_ψ(x, y)
```

Where:
- `x`: Input prompt
- `y`: Model-generated output
- `r`: Reward score (scalar)
- `ψ`: Model parameters

Reward models act as "teachers" throughout the LLM lifecycle, guiding continuous model improvement through feedback signals.

### Three Paradigms

| Type | Description | Representative Models |
|------|-------------|----------------------|
| **Discriminative RM** | Learn explicit reward functions (classification/ranking/regression) | ImageReward, VisionReward, PairRM |
| **Generative RM** | Implicitly model rewards through generation | GenRM, Self-Rewarding, Auto-J |
| **Implicit RM** | Utilize LLM internal states or training-free methods | Co-Reward, probability-based methods |

---

## RM Taxonomy

### Discriminative RM

Discriminative reward models evaluate output quality through explicit scoring functions.

#### 🔹 Classification Methods

Transform preference judgments into classification problems (good/bad, win/lose).

**Representative Papers**:
"""

# 添加判别式 RM 论文
if categorized['discriminative']:
    for paper in sorted(categorized['discriminative'], key=lambda x: x['year'], reverse=True)[:20]:
        readme_content += format_paper(paper) + "\n"

readme_content += """
[See all discriminative RM papers](#discriminative-reward-models)

#### 🔹 Ranking Methods

Learn comparison functions to rank multiple candidate outputs.

#### 🔹 Regression Methods

Directly predict continuous reward scores.

#### 🔹 Model Ensembling

Combine outputs from multiple reward models.

---

### Generative RM

Generative reward models implicitly model reward signals through the generation process.

**Representative Papers**:
"""

# 添加生成式 RM 论文
if categorized['generative']:
    for paper in sorted(categorized['generative'], key=lambda x: x['year'], reverse=True)[:15]:
        readme_content += format_paper(paper) + "\n"

readme_content += """
[See all generative RM papers](#generative-reward-models)

---

### Implicit RM

Implicit reward models don't require explicit reward function training.

---

## Application Scenarios

### Data Processing

Reward models are used in data preprocessing for selecting and annotating high-quality training data.

### RL Training

Reward models provide core feedback signals in RLHF/GRPO training.

**Key Applications**:
- Preference Alignment: InstructGPT, GPT-4, Claude series
- Reasoning Verification: Math-Shepherd, DeepSeekMath series

### Test-Time Scaling

Reward models guide generation and selection during inference.

---

## Evaluation Benchmarks

### 📊 Output Quality Evaluation (16 benchmarks)

| Name | Domain | Scale | Description |
|------|--------|-------|-------------|
| **ViLBench** | Vision-Language | 500+ | Process reward modeling suite |
| **VLRMBench** | Vision-Language | 12,000+ | Math reasoning, hallucination detection |
| **Multimodal RewardBench** | Multimodal | 5,211 triplets | Expert-annotated preferences |
| **VL-RewardBench** | Vision-Language | 1,250 pairs | Challenging preference pairs |
| **MJ-Bench** | Text-to-Image | - | Alignment, safety, quality, bias |
| **MLLM-as-a-Judge** | Multimodal | - | Multimodal judgment benchmark |
| **Libra Bench** | Math | 3,740 samples | Competition-level math problems |
| **AceMath-RewardBench** | Math | 7 benchmarks | rm@8 evaluation |
| **RewardMATH** | Math | MATH500 | Robustness evaluation |
| **EvoCodeBench** | Code | 10 domains | Real programming domains |
| **BigCodeBench** | Code | 1,140 tasks | Practical programming tasks |
| **DevEval** | Code | 1,874 tasks | Repository-level tasks |
| **LiveCodeBench** | Code | - | Timestamp-based contamination prevention |
| **Med-RewardBench** | Medical | 1,026 cases | Multimodal medical cases |
| **VerifyBench** | General | 4,000+ | Verification benchmark |
| **JudgeBench** | General | - | LLM judgment evaluation |

### 📊 Human Preference Alignment (8 benchmarks)

| Name | Domain | Scale | Description |
|------|--------|-------|-------------|
| **RewardBench** | General | - | Dialogue, reasoning, safety |
| **RewardBench 2** | General | 6 domains | Extended version |
| **RAG-RewardBench** | RAG | 1,485 pairs | RAG scenario preferences |
| **PPE** | General | - | RLHF performance prediction |
| **RMB** | General | 49+ scenarios | Real-world scenarios |
| **M-RewardBench** | Multilingual | 23 languages, 2,870 pairs | Multilingual preferences |
| **RM-Bench** | General | - | Style bias testing |
| **OR-Bench** | Safety | 80,000 samples | Over-refusal detection |

### 📊 Process Quality Evaluation (5 benchmarks)

| Name | Domain | Scale | Description |
|------|--------|-------|-------------|
| **Socratic-PRMBench** | Reasoning | 2,995 paths, 6 modes | Socratic reasoning |
| **PRMBench** | Reasoning | 6,216 questions, 83K steps | Step-level annotations |
| **ProcessBench** | Math | 3,400 questions | Competition math |
| **Agent-RewardBench** | Agent | 7 scenarios | Multimodal agent |
| **VisualProcessBench** | Multimodal | 2,866 cases | Multimodal reasoning |

---

## Milestone Models

### 🗓️ Development Timeline

| Year | Model/Event | Key Features | Paper |
|------|------------|--------------|-------|
| **2017** | RLHF Foundation (Christiano et al.) | Deep RL + human preferences | [NeurIPS 2017](https://arxiv.org/abs/1706.03741) |
| **2019** | GPT-2 + Human Preferences | Language model fine-tuning | [arXiv:1909.08593](https://arxiv.org/abs/1909.08593) |
| **2020** | Learning to Summarize | RLHF for summarization | [NeurIPS 2020](https://arxiv.org/abs/2009.01325) |
| **2022** | InstructGPT | Instruction following | [NeurIPS 2022](https://arxiv.org/abs/2203.02155) |
| **2023** | **GPT-4** | Integrated RM pipeline | [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) |
| **2023** | **ImageReward** | Text-to-image preference learning | [NeurIPS 2023](https://arxiv.org/abs/2304.05977) |
| **2023** | **Math-Shepherd** | Annotation-free math verification | [arXiv:2312.08935](https://arxiv.org/abs/2312.08935) |
| **2024** | **Gemma 2** | WARM weight-averaged RM | arXiv |
| **2024** | **VisionReward** | Fine-grained multi-dimensional preferences | [arXiv:2412.21059](https://arxiv.org/abs/2412.21059) |
| **2024** | **Self-Rewarding LMs** | Self-generated rewards | [ICML 2024](https://arxiv.org/abs/2401.10020) |
| **2025** | **DeepSeekMath-V2** | Self-verifiable math reasoning | [arXiv:2511.22570](https://arxiv.org/abs/2511.22570) |
| **2025** | **Gemma 3** | Multi-task RM system | [arXiv:2503.19786](https://arxiv.org/abs/2503.19786) |
| **2025** | **Qwen 3** | 20+ task reward system | [arXiv:2505.09388](https://arxiv.org/abs/2505.09388) |

---

## Challenges and Future

### 🚧 Current Challenges

1. **Reward Hacking** - Models learn to "game" reward functions
2. **Long-context Forgetting** - Difficulty in preference modeling for long contexts
3. **Scalability of Generative RMs** - High inference costs
4. **Information-sparse Scalar Rewards** - Single scores can't capture multi-dimensional preferences
5. **Process Supervision Complexity** - High cost of step-level annotations
6. **Multimodal Alignment Complexity** - Difficulty in defining cross-modal preferences

### 🔮 Future Directions

1. **Adaptive Reward Modeling** - Dynamically adjust reward functions based on tasks
2. **Explainable Reward Signals** - Provide human-understandable feedback
3. **Multi-objective Reward Optimization** - Balance quality, safety, and diversity
4. **Active Learning and Online Adaptation** - Continuously learn preferences from interactions
5. **Cross-domain Transfer** - Generalized reward representations

---

## Complete Paper List

### Statistics

- **Total Papers**: {total_papers}
- **By Category**:
  - Discriminative RM: {disc_count}
  - Generative RM: {gen_count}
  - General RM: {general_count}
  - Other: {other_count}
- **By Domain**:
  - Math Reasoning: {math_count}
  - Code Generation: {code_count}
  - Multimodal: {mm_count}
  - Agent: {agent_count}

### Discriminative Reward Models
"""

# 统计数据
total_papers = len(papers)
disc_count = len(categorized['discriminative'])
gen_count = len(categorized['generative'])
general_count = len(categorized['general'])
other_count = len(categorized['other'])
math_count = len(domain_grouped['math'])
code_count = len(domain_grouped['code'])
mm_count = len(domain_grouped['multimodal'])
agent_count = len(domain_grouped['agent'])

readme_content = readme_content.format(
    total_papers=total_papers,
    disc_count=disc_count,
    gen_count=gen_count,
    general_count=general_count,
    other_count=other_count,
    math_count=math_count,
    code_count=code_count,
    mm_count=mm_count,
    agent_count=agent_count
)

# 添加所有判别式 RM 论文
for paper in sorted(categorized['discriminative'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

readme_content += "\n### Generative Reward Models\n\n"
for paper in sorted(categorized['generative'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

readme_content += "\n### General Reward Models\n\n"
for i, paper in enumerate(sorted(categorized['general'], key=lambda x: x['year'], reverse=True)):
    readme_content += format_paper(paper) + "\n"
    # 每50篇添加一个分隔
    if (i + 1) % 50 == 0:
        readme_content += "\n"

readme_content += "\n### Papers by Domain\n\n"
readme_content += "#### 🔢 Math Reasoning\n\n"
for paper in sorted(domain_grouped['math'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

readme_content += "\n#### 💻 Code Generation\n\n"
for paper in sorted(domain_grouped['code'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

readme_content += "\n#### 🎨 Multimodal\n\n"
for paper in sorted(domain_grouped['multimodal'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

readme_content += "\n#### 🤖 Agent\n\n"
for paper in sorted(domain_grouped['agent'], key=lambda x: x['year'], reverse=True):
    readme_content += format_paper(paper) + "\n"

# 添加结尾
readme_content += """
---

## Citation

If this project helps your research, please cite our paper:

```bibtex
@article{awesomerm2025,
  title={Good Teachers, Better Students: A Survey of Reward Models for LLM},
  author={[Author List]},
  journal={arXiv preprint arXiv:XXXX.XXXXX},
  year={2025}
}
```

---

## Contributing

We welcome community contributions! To add papers, fix errors, or improve content:

1. **Fork this repository**
2. **Create a new branch** (`git checkout -b feature/your-contribution`)
3. **Commit your changes** (`git commit -m 'Add some papers'`)
4. **Push to the branch** (`git push origin feature/your-contribution`)
5. **Create a Pull Request**

### Format for Adding Papers

Please follow this format when adding papers:

```markdown
- **[Paper Title](arXiv link)** - Brief description (1-2 sentences)
  - Authors, Conference/Journal, Year
  - Key contributions: [List 1-3 points]
  - Code: [GitHub link if available]
```

---

## 📧 Contact Us

- **Issue Reports**: [GitHub Issues](https://github.com/linjh1118/AwesomeRM/issues)
- **Email**: [Contact Email]
- **Project Website**: [https://linjh1118.github.io/AwesomeRM](https://linjh1118.github.io/AwesomeRM)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

Thanks to all researchers and developers contributing to the reward models field. Special thanks to:

- OpenAI, Anthropic, Google DeepMind for pioneering work in RLHF
- All contributors of open-source benchmarks and datasets
- Community feedback and suggestions

---

<p align="center">
  <b>⭐ If this project helps you, please give us a Star! ⭐</b>
</p>

<p align="center">
  Made with ❤️ by the AwesomeRM Team
</p>
"""

# 保存文件
with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write(readme_content)

print(f"✅ README.md 已生成！")
print(f"   总论文数: {total_papers}")
print(f"   判别式 RM: {disc_count}")
print(f"   生成式 RM: {gen_count}")
print(f"   一般 RM: {general_count}")
print(f"   数学推理: {math_count}")
print(f"   代码生成: {code_count}")
print(f"   多模态: {mm_count}")
print(f"   Agent: {agent_count}")
