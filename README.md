# 🚀 CrazyInvest - AI驱动的智能投资组合分析系统

## 📋 项目简介

CrazyInvest是一个基于NVIDIA NeMo Agent Toolkit构建的AI驱动智能投资组合分析系统，集成了真实的LLM调用、五次博弈分析、新闻情绪分析、技术分析等核心功能。

## ✨ 核心特性

### 🤖 AI分析能力
- **真实LLM调用**: 集成Bailian API进行真实的AI分析
- **五次博弈分析**: 保守型vs激进型AI智能辩论
- **新闻情绪分析**: 实时新闻情绪识别和催化剂分析
- **技术分析**: 基于技术指标的智能投资建议

### 📊 数据源集成
- **实时市场数据**: Yahoo Finance API (美股/港股)
- **A股数据**: 东方财富API
- **新闻数据**: Tavily API + 东方财富新闻
- **评论数据**: 东方财富股吧评论分析

### 🎯 多市场支持
- **美股**: AAPL, MSFT, NVDA, GOOGL, AMZN等
- **港股**: 腾讯、阿里巴巴等
- **A股**: 平安银行、招商银行等

## 🏗️ 系统架构

```
investment_demo/
├── agents/                    # AI智能体
│   ├── deep_research_agent.py     # 深度研究分析智能体
│   ├── critical_thinking_agent.py # 五次博弈分析智能体
│   └── portfolio_agent.py         # 投资组合管理智能体
├── tools/                     # 工具模块
│   ├── bailian_llm_client.py      # Bailian LLM客户端
│   ├── tavily_news_fetcher.py     # Tavily新闻获取
│   ├── real_financial_data.py     # 实时金融数据
│   └── real_news_analysis.py      # 新闻情绪分析
├── static/                    # 前端界面
│   └── deep_portfolio_report.html # 投资组合报告页面
└── main.py                    # FastAPI服务入口
```

## 🚀 快速开始

### 1. 环境配置
```bash
# 安装依赖
pip install -r requirements.txt

# 配置环境变量
export BAILIAN_API_KEY="your_bailian_api_key"
export TAVILY_API_KEY="your_tavily_api_key"
```

### 2. 启动服务
```bash
cd investment_demo
python main.py
```

### 3. 访问界面
打开浏览器访问: `http://localhost:8000/portfolio_demo.html`

## 📝 使用示例

### 输入投资组合
```
AAPL,Apple Inc.,50
MSFT,Microsoft Corp.,40
NVDA,NVIDIA Corp.,30
```

### 生成分析报告
1. 点击"添加到投资组合"
2. 点击"深度研究分析"
3. 等待3-5分钟AI分析完成
4. 查看完整的投资分析报告

## 🔧 技术栈

- **后端**: FastAPI + Python 3.9+
- **AI框架**: NVIDIA NeMo Agent Toolkit
- **LLM**: Bailian API (通义千问)
- **数据源**: Yahoo Finance, 东方财富, Tavily
- **前端**: HTML + CSS + JavaScript
- **异步处理**: asyncio + httpx

## 📊 分析报告内容

### 1. 投资组合概览
- 股票数量、总市值、盈亏情况
- 各股票权重分布

### 2. 个股深度分析
- **市场数据**: 实时价格、涨跌幅、成交量
- **财务指标**: PE/PB比率、市值、换手率
- **技术分析**: RSI、MACD、支撑阻力位
- **新闻情绪**: 正面/负面/中性新闻分析
- **评论情绪**: 股吧评论情绪量化评分

### 3. 五次博弈分析
- **保守型分析**: 风险点识别、保守建议
- **激进型分析**: 增长点识别、激进建议
- **最终结论**: 综合投资建议

### 4. 综合投资建议
- 整体投资策略
- 风险控制措施
- 操作建议

## 🎯 创新亮点

1. **真实AI分析**: 不是模板化报告，而是基于真实LLM的个性化分析
2. **多维度博弈**: 保守vs激进AI智能体辩论，提供多角度投资视角
3. **实时数据**: 集成多个数据源，确保分析基于最新市场信息
4. **个性化分析**: 每只股票都有独特的分析结果，避免千篇一律

## 📈 性能特点

- **分析速度**: 5只股票完整分析约3-5分钟
- **数据准确性**: 实时市场数据，确保分析时效性
- **AI质量**: 基于通义千问大模型，分析质量高
- **用户体验**: 简洁直观的Web界面

## 🔮 未来规划

- [ ] 支持更多市场（港股、A股扩展）
- [ ] 增加更多技术指标
- [ ] 集成更多新闻源
- [ ] 添加投资组合优化建议
- [ ] 支持历史回测功能

## 📞 联系方式

- **项目地址**: https://github.com/Hewaxira/CrazyInvest
- **技术栈**: NVIDIA NeMo Agent Toolkit + Bailian API
- **开发时间**: 2025年9月

---

**CrazyInvest - 让AI为您的投资决策提供智能支持！** 🚀📈
