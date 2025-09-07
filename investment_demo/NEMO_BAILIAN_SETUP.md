# NVIDIA NeMo Agent Toolkit + 百炼API Investment Agent 配置指南

## 🎯 概述

本Investment Agent基于**NVIDIA NeMo Agent Toolkit**构建，使用**百炼API (Bailian)**作为主要LLM，提供专业的投资分析功能。

## 🏗️ 架构基础

### 核心原则
1. **必须使用NVIDIA NeMo Agent Toolkit** - 所有功能都基于NeMo框架
2. **百炼API作为主要LLM** - 使用qwen-plus模型进行中文投资分析
3. **前端辅助应用交互** - 提供用户友好的Web界面

### 技术栈
- **后端**: NVIDIA NeMo Agent Toolkit + FastAPI
- **LLM**: 百炼API (qwen-plus)
- **前端**: HTML/CSS/JavaScript
- **工具**: 股票数据、情感分析、新闻分析、技术分析

## ⚙️ 配置说明

### 1. LLM配置 (configs/nemo_investment_config.yml)

```yaml
llms:
  # 主要LLM - 使用百炼API (Bailian)
  bailian_llm:
    _type: openai
    model_name: "qwen-plus"
    api_key: "sk-f56610e3a8904dfb90a098c700d3f284"
    base_url: "https://dashscope.aliyuncs.com/compatible-mode/v1"
    temperature: 0.1
    max_tokens: 2000
```

### 2. 工作流配置

所有工作流都使用`bailian_llm`:
- `basic_investment_analysis` - 基础投资分析
- `deep_research_analysis` - 深度研究分析
- `portfolio_management` - 投资组合管理
- `critical_thinking_analysis` - 批判性思维分析

### 3. 工具配置

基于NeMo Agent Toolkit的工具:
- `stock_market_data` - 股票市场数据
- `sentiment_analysis` - 情感分析
- `news_analysis` - 新闻分析
- `technical_analysis` - 技术分析
- `portfolio_manager` - 投资组合管理

## 🚀 启动方式

### 方法1: 使用NeMo Agent Toolkit (推荐)

```bash
# 1. 确保NeMo Agent Toolkit已安装
cd ../NeMo-Agent-Toolkit
source .venv/bin/activate

# 2. 启动Investment Agent
cd ../investment_demo
./start_investment_agent.sh
```

### 方法2: 使用aiq命令

```bash
# 设置环境变量
export TAVILY_API_KEY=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
export DASHSCOPE_API_KEY=sk-f56610e3a8904dfb90a098c700d3f284

# 启动服务
aiq serve --config_file configs/nemo_investment_config.yml --host 0.0.0.0 --port 8000
```

### 方法3: 使用FastAPI (开发模式)

```bash
# 启动开发服务器
python -c "from main import app; import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8000, reload=True)"
```

## 📊 功能特性

### 1. 智能体架构
- **综合投资组合智能体** - 整合所有分析功能
- **专业报告生成器** - 基于专业模板生成报告
- **多智能体协作** - 9+个智能体并行分析

### 2. 分析维度
- **市场走势分析** - 技术面、基本面分析
- **投资者情绪分析** - 情感分析、情绪打分
- **公司公告分析** - 利好利空公告分类
- **综合投资建议** - 基于多维度分析的建议

### 3. 专业报告
- **结构化报告** - 符合投资分析行业标准
- **量化评分** - 情绪得分、综合评分
- **投资策略** - 具体策略和资产配置建议
- **风险管控** - 多层次风险评估

## 🌐 访问地址

- **主页面**: http://localhost:8000/
- **NeMo演示页面**: http://localhost:8000/nemo-demo
- **API文档**: http://localhost:8000/docs
- **综合投资组合分析**: http://localhost:8000/nemo-demo (点击"综合投资组合分析"按钮)

## 🔧 环境要求

### 必需组件
1. **NVIDIA NeMo Agent Toolkit** - 核心框架
2. **百炼API Key** - LLM服务
3. **Python 3.12+** - 运行环境
4. **uv包管理器** - 依赖管理

### 环境变量
```bash
export TAVILY_API_KEY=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
export DASHSCOPE_API_KEY=sk-f56610e3a8904dfb90a098c700d3f284
```

## 📝 使用示例

### 1. 单股票分析
```bash
curl -X POST "http://localhost:8000/comprehensive-portfolio-analysis" \
  -H "Content-Type: application/json" \
  -d '{"symbols": ["688256"], "company_names": ["寒武纪-U"]}'
```

### 2. 投资组合分析
```bash
curl -X POST "http://localhost:8000/comprehensive-portfolio-analysis" \
  -H "Content-Type: application/json" \
  -d '{"symbols": ["688256", "000001", "00700"], "company_names": ["寒武纪-U", "平安银行", "腾讯控股"]}'
```

### 3. 前端交互
1. 访问 http://localhost:8000/nemo-demo
2. 输入股票代码和公司名称
3. 点击"综合投资组合分析"按钮
4. 查看完整的专业分析报告

## 🎯 核心优势

### 1. 基于NeMo Agent Toolkit
- **标准化框架** - 使用NVIDIA官方框架
- **工具生态** - 丰富的工具和组件
- **可扩展性** - 易于添加新功能

### 2. 百炼API集成
- **中文理解** - 优秀的中文投资分析能力
- **成本效益** - 相对较低的API成本
- **稳定性** - 阿里云提供的稳定服务

### 3. 专业投资分析
- **多维度分析** - 技术面、基本面、情绪面、新闻面
- **智能体协作** - 多个专业智能体协同工作
- **专业报告** - 符合行业标准的分析报告

## 🛠️ 故障排除

### 1. NeMo Agent Toolkit未安装
```bash
# 运行安装脚本
cd ..
./install.sh
```

### 2. 百炼API调用失败
- 检查API Key是否正确
- 确认网络连接正常
- 查看API配额是否充足

### 3. 服务启动失败
- 检查端口8000是否被占用
- 确认Python环境正确
- 查看错误日志

## 📚 相关文档

- [NVIDIA NeMo Agent Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit)
- [百炼API文档](https://help.aliyun.com/zh/dashscope/)
- [Investment Agent API文档](http://localhost:8000/docs)

---

**记住**: 我们investment agent需要在NVIDIA NeMo Agent Toolkit的基础上打造一切！🚀
