/**
 * AwesomeRM - 主交互脚本
 */

// 全局变量
let allPapers = [];
let currentFilters = {
  search: '',
  category: 'all',
  domain: 'all',
  year: 'all'
};

// ============================================
// 初始化
// ============================================
document.addEventListener('DOMContentLoaded', () => {
  console.log('AwesomeRM 初始化...');

  // 加载论文数据
  loadPapers();

  // 初始化 Benchmark 标签
  initBenchmarkTabs();
  renderBenchmarks('output_quality');

  // 绑定事件监听器
  bindEventListeners();

  // 平滑滚动
  initSmoothScroll();
});

// ============================================
// 加载论文数据
// ============================================
async function loadPapers() {
  try {
    const response = await fetch('assets/js/papers.json');
    if (!response.ok) {
      throw new Error('无法加载论文数据');
    }
    allPapers = await response.json();
    console.log(`成功加载 ${allPapers.length} 篇论文`);

    // 更新统计数字
    document.getElementById('paper-count').textContent = allPapers.length;

    // 渲染论文
    renderPapers(allPapers);
  } catch (error) {
    console.error('加载论文失败:', error);
    showError('加载论文数据失败，请刷新页面重试');
  }
}

// ============================================
// 渲染论文列表
// ============================================
function renderPapers(papers) {
  const grid = document.getElementById('papers-grid');
  const noResults = document.getElementById('no-results');

  if (papers.length === 0) {
    grid.innerHTML = '';
    noResults.classList.remove('hidden');
    return;
  }

  noResults.classList.add('hidden');

  grid.innerHTML = papers.map((paper, index) => {
    const arxivLink = paper.arxiv ? `https://arxiv.org/abs/${paper.arxiv}` : paper.url || '#';
    const hasLink = paper.arxiv || paper.url;

    return `
      <div class="paper-card fade-in" style="animation-delay: ${index * 0.05}s">
        <div class="paper-title">${escapeHtml(paper.title)}</div>
        <div class="paper-meta">
          <div>👤 ${escapeHtml(paper.authors)}</div>
          <div>📅 ${paper.year} ${paper.venue ? `· ${escapeHtml(paper.venue)}` : ''}</div>
        </div>
        <div class="paper-tags">
          ${paper.categories.map(cat => `
            <span class="tag tag-category">${getCategoryLabel(cat)}</span>
          `).join('')}
          ${paper.domains.map(domain => `
            <span class="tag tag-domain">${getDomainLabel(domain)}</span>
          `).join('')}
        </div>
        ${hasLink ? `
          <div class="paper-links">
            <a href="${arxivLink}" target="_blank" class="paper-link">
              📄 ${paper.arxiv ? 'arXiv' : '查看论文'}
            </a>
          </div>
        ` : ''}
      </div>
    `;
  }).join('');
}

// ============================================
// 筛选论文
// ============================================
function filterPapers() {
  let filtered = allPapers;

  // 搜索过滤
  if (currentFilters.search) {
    const query = currentFilters.search.toLowerCase();
    filtered = filtered.filter(paper =>
      paper.title.toLowerCase().includes(query) ||
      paper.authors.toLowerCase().includes(query) ||
      paper.id.toLowerCase().includes(query)
    );
  }

  // 类别过滤
  if (currentFilters.category !== 'all') {
    filtered = filtered.filter(paper =>
      paper.categories.includes(currentFilters.category)
    );
  }

  // 领域过滤
  if (currentFilters.domain !== 'all') {
    filtered = filtered.filter(paper =>
      paper.domains.includes(currentFilters.domain)
    );
  }

  // 年份过滤
  if (currentFilters.year !== 'all') {
    if (currentFilters.year === '2021-') {
      filtered = filtered.filter(paper => {
        const year = parseInt(paper.year);
        return year <= 2021;
      });
    } else {
      filtered = filtered.filter(paper => paper.year === currentFilters.year);
    }
  }

  renderPapers(filtered);
}

// ============================================
// Benchmark 标签切换
// ============================================
function initBenchmarkTabs() {
  const tabs = document.querySelectorAll('.tab');
  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      // 移除所有活动状态
      tabs.forEach(t => t.classList.remove('active'));
      // 添加当前活动状态
      tab.classList.add('active');
      // 渲染对应数据
      const category = tab.dataset.tab;
      renderBenchmarks(category);
    });
  });
}

// ============================================
// 渲染 Benchmarks
// ============================================
function renderBenchmarks(category) {
  const tbody = document.getElementById('benchmark-tbody');
  const data = benchmarks[category] || [];

  if (data.length === 0) {
    tbody.innerHTML = '<tr><td colspan="4" style="text-align:center;">暂无数据</td></tr>';
    return;
  }

  tbody.innerHTML = data.map(bench => `
    <tr>
      <td><strong>${escapeHtml(bench.name)}</strong></td>
      <td>${escapeHtml(bench.domain)}</td>
      <td>${escapeHtml(bench.scale || '-')}</td>
      <td>${escapeHtml(bench.description)}</td>
    </tr>
  `).join('');
}

// ============================================
// 事件监听器
// ============================================
function bindEventListeners() {
  // 搜索输入
  const searchInput = document.getElementById('search-input');
  searchInput.addEventListener('input', debounce((e) => {
    currentFilters.search = e.target.value;
    filterPapers();
  }, 300));

  // 类别筛选
  const categoryFilter = document.getElementById('category-filter');
  categoryFilter.addEventListener('change', (e) => {
    currentFilters.category = e.target.value;
    filterPapers();
  });

  // 领域筛选
  const domainFilter = document.getElementById('domain-filter');
  domainFilter.addEventListener('change', (e) => {
    currentFilters.domain = e.target.value;
    filterPapers();
  });

  // 年份筛选
  const yearFilter = document.getElementById('year-filter');
  yearFilter.addEventListener('change', (e) => {
    currentFilters.year = e.target.value;
    filterPapers();
  });
}

// ============================================
// 平滑滚动
// ============================================
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const href = this.getAttribute('href');
      if (href === '#' || !href) return;

      e.preventDefault();
      const target = document.querySelector(href);
      if (target) {
        const navbarHeight = 70; // 导航栏高度
        const targetPosition = target.getBoundingClientRect().top + window.pageYOffset - navbarHeight;
        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth'
        });
      }
    });
  });
}

// ============================================
// 工具函数
// ============================================

// 防抖函数
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

// HTML 转义
function escapeHtml(text) {
  const map = {
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;'
  };
  return String(text).replace(/[&<>"']/g, m => map[m]);
}

// 获取类别标签
function getCategoryLabel(category) {
  const labels = {
    'discriminative': '判别式',
    'generative': '生成式',
    'implicit': '隐式',
    'general': '一般',
    'other': '其他'
  };
  return labels[category] || category;
}

// 获取领域标签
function getDomainLabel(domain) {
  const labels = {
    'math': '数学',
    'code': '代码',
    'multimodal': '多模态',
    'agent': 'Agent',
    'medical': '医疗',
    'general': '通用'
  };
  return labels[domain] || domain;
}

// 显示错误信息
function showError(message) {
  const grid = document.getElementById('papers-grid');
  grid.innerHTML = `
    <div class="paper-card" style="grid-column: 1 / -1; text-align: center; padding: 2rem;">
      <p style="color: #f5576c; font-size: 1.2rem; margin-bottom: 1rem;">❌ ${message}</p>
      <button onclick="location.reload()" class="btn btn-primary">刷新页面</button>
    </div>
  `;
}

// ============================================
// 导航栏滚动效果
// ============================================
let lastScroll = 0;
window.addEventListener('scroll', () => {
  const navbar = document.querySelector('.navbar');
  const currentScroll = window.pageYOffset;

  if (currentScroll > 100) {
    navbar.style.background = 'rgba(15, 15, 30, 0.95)';
    navbar.style.boxShadow = '0 2px 10px rgba(0, 0, 0, 0.3)';
  } else {
    navbar.style.background = 'rgba(15, 15, 30, 0.9)';
    navbar.style.boxShadow = 'none';
  }

  lastScroll = currentScroll;
});

// ============================================
// 页面加载动画
// ============================================
window.addEventListener('load', () => {
  // 添加淡入动画
  document.body.style.opacity = '0';
  setTimeout(() => {
    document.body.style.transition = 'opacity 0.5s';
    document.body.style.opacity = '1';
  }, 100);
});

console.log('AwesomeRM 脚本加载完成 ✅');
