// Benchmark 数据 - 从 Section 5 提取
const benchmarks = {
  "output_quality": [
    {
      "name": "ViLBench",
      "fullName": "Visual-Language Process Reward Modeling Suite",
      "domain": "图像推理",
      "scale": "500+",
      "description": "视觉-语言过程奖励建模套件",
      "paper": "tu2025vilbench",
      "url": ""
    },
    {
      "name": "VLRMBench",
      "fullName": "Visual Language Reward Model Benchmark",
      "domain": "图像推理",
      "scale": "12,000+ 问题",
      "description": "涵盖数学推理、幻觉检测",
      "paper": "ruan2025vlrmbench",
      "url": ""
    },
    {
      "name": "Multimodal RewardBench",
      "fullName": "Multimodal Reward Benchmark",
      "domain": "图像推理",
      "scale": "5,211 三元组",
      "description": "专家标注的多模态偏好三元组",
      "paper": "yasunaga2025multimodal",
      "url": ""
    },
    {
      "name": "VL-RewardBench",
      "fullName": "Vision-Language Reward Benchmark",
      "domain": "图像推理",
      "scale": "1,250 偏好对",
      "description": "挑战性视觉-语言偏好对",
      "paper": "li2025vl",
      "url": ""
    },
    {
      "name": "MJ-Bench",
      "fullName": "Multi-dimensional Judgment Benchmark",
      "domain": "文生图",
      "scale": "",
      "description": "评估对齐、安全、质量、偏差",
      "paper": "chen2024mj",
      "url": ""
    },
    {
      "name": "MLLM-as-a-Judge",
      "fullName": "Multimodal LLM as Judge",
      "domain": "多模态",
      "scale": "",
      "description": "多模态判断基准",
      "paper": "chen2024mllm",
      "url": ""
    },
    {
      "name": "Libra Bench",
      "fullName": "Libra Benchmark",
      "domain": "数学推理",
      "scale": "3,740 样本",
      "description": "竞赛级数学问题",
      "paper": "zhou2025libra",
      "url": ""
    },
    {
      "name": "AceMath-RewardBench",
      "fullName": "AceMath Reward Benchmark",
      "domain": "数学推理",
      "scale": "7 个基准",
      "description": "rm@8 评估方法",
      "paper": "liu2024acemath",
      "url": ""
    },
    {
      "name": "RewardMATH",
      "fullName": "Reward MATH",
      "domain": "数学推理",
      "scale": "MATH500",
      "description": "鲁棒性评估",
      "paper": "kim2024evaluating",
      "url": ""
    },
    {
      "name": "EvoCodeBench",
      "fullName": "Evolution Code Benchmark",
      "domain": "代码生成",
      "scale": "10 个领域",
      "description": "真实编程领域",
      "paper": "li2024evocodebench",
      "url": ""
    },
    {
      "name": "BigCodeBench",
      "fullName": "Big Code Benchmark",
      "domain": "代码生成",
      "scale": "1,140 任务",
      "description": "实用编程任务",
      "paper": "zhuo2024bigcodebench",
      "url": ""
    },
    {
      "name": "DevEval",
      "fullName": "Development Evaluation",
      "domain": "代码生成",
      "scale": "1,874 任务",
      "description": "仓库级任务",
      "paper": "li2024deveval",
      "url": ""
    },
    {
      "name": "LiveCodeBench",
      "fullName": "Live Code Benchmark",
      "domain": "代码生成",
      "scale": "",
      "description": "时间戳防污染基准",
      "paper": "jain2024livecodebench",
      "url": ""
    },
    {
      "name": "Med-RewardBench",
      "fullName": "Medical Reward Benchmark",
      "domain": "医疗",
      "scale": "1,026 病例",
      "description": "专家标注多模态病例",
      "paper": "ding2025med",
      "url": ""
    },
    {
      "name": "VerifyBench",
      "fullName": "Verification Benchmark",
      "domain": "通用",
      "scale": "4,000+ 问题",
      "description": "通用验证基准（含Hard版本）",
      "paper": "yan2025verifybench",
      "url": ""
    },
    {
      "name": "JudgeBench",
      "fullName": "Judge Benchmark",
      "domain": "通用",
      "scale": "",
      "description": "LLM判断评估",
      "paper": "tan2024judgebench",
      "url": ""
    }
  ],
  "human_preferences": [
    {
      "name": "RewardBench",
      "fullName": "Reward Benchmark",
      "domain": "通用",
      "scale": "",
      "description": "对话、推理、安全三元组",
      "paper": "lambert2024rewardbench",
      "url": ""
    },
    {
      "name": "RewardBench 2",
      "fullName": "Reward Benchmark 2",
      "domain": "通用",
      "scale": "6 个领域",
      "description": "扩展版本",
      "paper": "malik2025rewardbench",
      "url": ""
    },
    {
      "name": "RAG-RewardBench",
      "fullName": "RAG Reward Benchmark",
      "domain": "RAG",
      "scale": "1,485 偏好对",
      "description": "RAG场景偏好对",
      "paper": "jin2024rag",
      "url": ""
    },
    {
      "name": "PPE",
      "fullName": "Preference Proxy Evaluations",
      "domain": "通用",
      "scale": "",
      "description": "下游RLHF性能预测",
      "paper": "frick2024evaluate",
      "url": ""
    },
    {
      "name": "RMB",
      "fullName": "Reward Model Benchmark",
      "domain": "通用",
      "scale": "49+ 场景",
      "description": "真实场景基准",
      "paper": "zhou2024rmb",
      "url": ""
    },
    {
      "name": "M-RewardBench",
      "fullName": "Multilingual Reward Benchmark",
      "domain": "多语言",
      "scale": "23 种语言, 2,870 偏好对",
      "description": "多语言偏好基准",
      "paper": "gureja2024m",
      "url": ""
    },
    {
      "name": "RM-Bench",
      "fullName": "Reward Model Benchmark",
      "domain": "通用",
      "scale": "",
      "description": "风格偏差测试",
      "paper": "liu2024rm",
      "url": ""
    },
    {
      "name": "OR-Bench",
      "fullName": "Over-Refusal Benchmark",
      "domain": "安全",
      "scale": "80,000 样本",
      "description": "过度拒绝样本",
      "paper": "cui2024or",
      "url": ""
    }
  ],
  "process_quality": [
    {
      "name": "Socratic-PRMBench",
      "fullName": "Socratic Process Reward Model Benchmark",
      "domain": "推理",
      "scale": "2,995 路径, 6 种模式",
      "description": "苏格拉底式推理过程",
      "paper": "cui2024or",
      "url": ""
    },
    {
      "name": "PRMBench",
      "fullName": "Process Reward Model Benchmark",
      "domain": "推理",
      "scale": "6,216 问题, 83,456 步级标签",
      "description": "步级标注基准",
      "paper": "song2025prmbench",
      "url": ""
    },
    {
      "name": "ProcessBench",
      "fullName": "Process Benchmark",
      "domain": "数学",
      "scale": "3,400 问题",
      "description": "竞赛数学问题",
      "paper": "zheng2024processbench",
      "url": ""
    },
    {
      "name": "Agent-RewardBench",
      "fullName": "Agent Reward Benchmark",
      "domain": "Agent",
      "scale": "7 个场景",
      "description": "多模态Agent场景",
      "paper": "men2025agent",
      "url": ""
    },
    {
      "name": "VisualProcessBench",
      "fullName": "Visual Process Benchmark",
      "domain": "多模态",
      "scale": "2,866 案例",
      "description": "多模态推理案例",
      "paper": "wang2025visualprm",
      "url": ""
    }
  ]
};

// 导出供主脚本使用
if (typeof module !== 'undefined' && module.exports) {
  module.exports = benchmarks;
}
