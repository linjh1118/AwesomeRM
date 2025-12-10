#!/usr/bin/env python3
"""
从 BIB 文件提取论文数据并生成 JSON
"""
import re
import json
import os

BASE_DIR = "/mnt/bn/med-mllm-lfv2/linjh/project/learn/idke/miro/work_rm"
BIB_FILES = [
    os.path.join(BASE_DIR, "paper/ref.bib"),
    os.path.join(BASE_DIR, "paper/new_ref.bib"),
]
OUTPUT_FILE = os.path.join(BASE_DIR, "io_page/AwesomeRM/assets/js/papers.json")


def parse_bib_file(filepath):
    """解析 BIB 文件"""
    papers = []

    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # 匹配 @article, @inproceedings, @misc 等条目（改进的正则）
    # 匹配从 @ 开始到对应的 } 结束
    pattern = r'@(\w+)\{([^,\s]+),\s*(.*?)^\}'
    matches = re.finditer(pattern, content, re.DOTALL | re.MULTILINE)

    for match in matches:
        entry_type = match.group(1)
        cite_key = match.group(2).strip()
        fields_str = match.group(3)

        # 解析字段
        paper = {
            'id': cite_key,
            'type': entry_type,
            'title': '',
            'authors': '',
            'year': '',
            'venue': '',
            'arxiv': '',
            'url': '',
        }

        # 提取标题
        title_match = re.search(r'title\s*=\s*[{"]([^}"]+)[}"]', fields_str, re.IGNORECASE)
        if title_match:
            paper['title'] = title_match.group(1).strip()

        # 提取作者
        author_match = re.search(r'author\s*=\s*[{"]([^}"]+)[}"]', fields_str, re.IGNORECASE)
        if author_match:
            authors_str = author_match.group(1).strip()
            # 简化作者名称
            authors_list = authors_str.split(' and ')
            if len(authors_list) > 3:
                paper['authors'] = authors_list[0].strip() + ' et al.'
            else:
                paper['authors'] = ', '.join([a.strip() for a in authors_list])

        # 提取年份
        year_match = re.search(r'year\s*=\s*[{"]?(\d{4})[}"]?', fields_str, re.IGNORECASE)
        if year_match:
            paper['year'] = year_match.group(1)

        # 提取会议/期刊
        venue_patterns = [
            r'booktitle\s*=\s*[{"]([^}"]+)[}"]',
            r'journal\s*=\s*[{"]([^}"]+)[}"]',
            r'archivePrefix\s*=\s*[{"]?arXiv[}"]?',
        ]
        for pattern in venue_patterns:
            venue_match = re.search(pattern, fields_str, re.IGNORECASE)
            if venue_match:
                if 'arXiv' in pattern:
                    paper['venue'] = 'arXiv'
                else:
                    paper['venue'] = venue_match.group(1).strip()
                break

        # 提取 arXiv ID
        arxiv_patterns = [
            r'eprint\s*=\s*[{"]?(\d{4}\.\d+)[}"]?',
            r'arxiv:(\d{4}\.\d+)',
            r'arXiv preprint arXiv:(\d{4}\.\d+)',
        ]
        for pattern in arxiv_patterns:
            arxiv_match = re.search(pattern, fields_str, re.IGNORECASE)
            if arxiv_match:
                paper['arxiv'] = arxiv_match.group(1)
                break

        # 提取 URL
        url_match = re.search(r'url\s*=\s*[{"]([^}"]+)[}"]', fields_str, re.IGNORECASE)
        if url_match:
            paper['url'] = url_match.group(1).strip()

        # 只保留有标题的论文
        if paper['title']:
            papers.append(paper)

    return papers


def categorize_paper(paper):
    """自动分类论文"""
    title_lower = paper['title'].lower()
    cite_key_lower = paper['id'].lower()

    # 根据关键词分类
    categories = []
    domains = []

    # RM 类型分类
    discriminative_keywords = ['imagereward', 'visionreward', 'pairrm', 'helpsteer', 'hpsv2', 'hpsv3', 'pickscore']
    generative_keywords = ['genrm', 'self-rewarding', 'meta-rewarding', 'auto-j', 'llm-as-a-judge']
    rm_keywords = ['reward model', 'preference', 'rlhf', 'reinforcement learning from human feedback']

    if any(kw in cite_key_lower or kw in title_lower for kw in discriminative_keywords):
        categories.append('discriminative')
    if any(kw in cite_key_lower or kw in title_lower for kw in generative_keywords):
        categories.append('generative')
    if any(kw in title_lower for kw in rm_keywords):
        if not categories:
            categories.append('general')

    # 领域分类
    if any(kw in title_lower for kw in ['math', 'mathematic', 'reasoning', 'gsm8k', 'math500']):
        domains.append('math')
    if any(kw in title_lower for kw in ['code', 'programming', 'codegen', 'bigcodebench']):
        domains.append('code')
    if any(kw in title_lower for kw in ['multimodal', 'vision', 'image', 'video', 'visual', 'vlm']):
        domains.append('multimodal')
    if any(kw in title_lower for kw in ['medical', 'clinical', 'healthcare', 'diagnosis']):
        domains.append('medical')
    if any(kw in title_lower for kw in ['agent', 'tool', 'planning']):
        domains.append('agent')

    paper['categories'] = categories if categories else ['other']
    paper['domains'] = domains if domains else ['general']

    return paper


# 主处理流程
print("开始处理 BIB 文件...")
all_papers = []

for bib_file in BIB_FILES:
    if os.path.exists(bib_file):
        print(f"\n正在解析: {os.path.basename(bib_file)}")
        papers = parse_bib_file(bib_file)
        print(f"  提取论文数: {len(papers)}")
        all_papers.extend(papers)
    else:
        print(f"⚠️  文件不存在: {bib_file}")

# 去重（根据 cite key）
seen_ids = set()
unique_papers = []
for paper in all_papers:
    if paper['id'] not in seen_ids:
        seen_ids.add(paper['id'])
        paper = categorize_paper(paper)
        unique_papers.append(paper)

# 按年份排序（降序）
unique_papers.sort(key=lambda x: x.get('year', '0'), reverse=True)

# 保存 JSON
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    json.dump(unique_papers, f, indent=2, ensure_ascii=False)

print(f"\n✅ 论文数据已保存到: {OUTPUT_FILE}")
print(f"   总论文数: {len(unique_papers)}")
print(f"\n分类统计:")
print(f"  - 判别式 RM: {sum(1 for p in unique_papers if 'discriminative' in p['categories'])}")
print(f"  - 生成式 RM: {sum(1 for p in unique_papers if 'generative' in p['categories'])}")
print(f"  - 一般 RM: {sum(1 for p in unique_papers if 'general' in p['categories'])}")
print(f"\n领域统计:")
print(f"  - 数学推理: {sum(1 for p in unique_papers if 'math' in p['domains'])}")
print(f"  - 代码生成: {sum(1 for p in unique_papers if 'code' in p['domains'])}")
print(f"  - 多模态: {sum(1 for p in unique_papers if 'multimodal' in p['domains'])}")
print(f"  - Agent: {sum(1 for p in unique_papers if 'agent' in p['domains'])}")
