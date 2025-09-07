# Investment Demo - AI-Powered Portfolio Management

## 🎯 项目简介

这是一个基于NVIDIA NeMo Agent Toolkit构建的智能投资分析平台演示项目。该平台集成了多个AI智能体，提供投资组合管理、技术分析和情感分析功能。

## 🏗️ 系统架构

### 多智能体架构
- **Portfolio Agent**: 投资组合管理智能体
- **Market Agent**: 市场分析智能体  
- **Sentiment Agent**: 情感分析智能体

### 技术栈
- **后端**: FastAPI + Python
- **数据库**: SQLite
- **AI分析**: TextBlob + VADER + yfinance
- **API文档**: Swagger UI

## 🚀 快速开始

### 1. 安装依赖

```bash
cd investment_demo
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python start_demo.py
```

### 3. 访问API文档

打开浏览器访问: http://localhost:8000/docs

## 📊 主要功能

### 投资组合管理
- ✅ 创建投资组合
- ✅ 添加/删除股票持仓
- ✅ 实时计算盈亏
- ✅ 投资组合性能分析

### 技术分析
- ✅ 移动平均线 (MA 20/50/200)
- ✅ 相对强弱指数 (RSI)
- ✅ MACD指标
- ✅ 布林带
- ✅ 价格变化趋势

### 情感分析
- ✅ 新闻情感分析
- ✅ 社交媒体情感分析
- ✅ 多模型融合 (TextBlob + VADER)
- ✅ 情感趋势分析

## 🔧 API端点

### 投资组合管理
```bash
# 创建投资组合
POST /portfolio?user_id=user123&name=My Portfolio

# 获取投资组合
GET /portfolio/user123

# 更新投资组合 (买入/卖出)
PUT /portfolio/user123
{
  "action": "buy",
  "symbol": "AAPL",
  "quantity": 10,
  "price": 150.00
}

# 获取投资组合性能
GET /portfolio/user123/performance
```

### 市场分析
```bash
# 技术分析
GET /analysis/AAPL

# 市场数据
GET /market-data/AAPL

# 综合分析
GET /comprehensive-analysis/AAPL?include_sentiment=true
```

### 情感分析
```bash
# 文本情感分析
POST /sentiment-analysis
{
  "texts": ["AAPL is performing well", "Market looks positive"],
  "symbol": "AAPL"
}

# 股票情感分析
POST /sentiment-analysis/AAPL
{
  "news_texts": ["Apple reports strong earnings"],
  "social_texts": ["$AAPL to the moon!"]
}
```

## 🧪 演示功能

### 创建演示投资组合
```bash
GET /demo/portfolio
```

### 演示分析
```bash
GET /demo/analysis/AAPL
```

## 📈 使用示例

### 1. 创建投资组合
```python
import requests

# 创建投资组合
response = requests.post(
    "http://localhost:8000/portfolio",
    params={"user_id": "demo_user", "name": "My Portfolio"}
)
print(response.json())
```

### 2. 添加股票持仓
```python
# 买入股票
response = requests.put(
    "http://localhost:8000/portfolio/demo_user",
    json={
        "action": "buy",
        "symbol": "AAPL",
        "quantity": 10,
        "price": 150.00
    }
)
print(response.json())
```

### 3. 获取技术分析
```python
# 技术分析
response = requests.get("http://localhost:8000/analysis/AAPL")
analysis = response.json()
print(f"推荐: {analysis['technical_analysis']['recommendation']}")
print(f"RSI: {analysis['technical_analysis']['indicators']['rsi']}")
```

### 4. 情感分析
```python
# 情感分析
response = requests.post(
    "http://localhost:8000/sentiment-analysis",
    json={
        "texts": [
            "AAPL is showing strong performance",
            "Investors are optimistic about Apple's future"
        ],
        "symbol": "AAPL"
    }
)
sentiment = response.json()
print(f"整体情感: {sentiment['sentiment_analysis']['summary']['dominant_sentiment']}")
```

## 🔍 数据模型

### Portfolio (投资组合)
```python
{
  "user_id": "string",
  "name": "string", 
  "positions": [
    {
      "symbol": "AAPL",
      "quantity": 10,
      "buy_price": 150.00,
      "buy_date": "2024-01-01T00:00:00",
      "current_price": 155.00,
      "market_value": 1550.00,
      "gain_loss": 50.00,
      "gain_loss_percent": 3.33
    }
  ],
  "total_value": 1550.00,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

### Technical Analysis (技术分析)
```python
{
  "symbol": "AAPL",
  "market_data": {
    "current_price": 155.00,
    "volume": 50000000,
    "market_cap": 2500000000000,
    "pe_ratio": 25.5
  },
  "indicators": {
    "ma_20": 152.50,
    "ma_50": 148.75,
    "ma_200": 145.00,
    "rsi": 65.5,
    "macd": 2.5
  },
  "price_changes": {
    "change_1d": 2.5,
    "change_1w": 5.2,
    "change_1m": 8.7
  },
  "recommendation": "BUY",
  "confidence": 0.75
}
```

## 🛠️ 开发指南

### 项目结构
```
investment_demo/
├── models/           # 数据模型
│   ├── portfolio.py  # 投资组合模型
│   └── market.py     # 市场数据模型
├── agents/           # AI智能体
│   ├── portfolio_agent.py  # 投资组合智能体
│   ├── market_agent.py     # 市场分析智能体
│   └── sentiment_agent.py  # 情感分析智能体
├── database/         # 数据库
│   └── connection.py # 数据库连接
├── main.py          # FastAPI应用
├── start_demo.py    # 启动脚本
└── requirements.txt # 依赖包
```

### 扩展功能

#### 添加新的技术指标
```python
# 在 market_agent.py 中添加
def _calculate_new_indicator(self, prices: pd.Series) -> float:
    # 实现新的技术指标
    pass
```

#### 添加新的情感分析模型
```python
# 在 sentiment_agent.py 中添加
def _analyze_with_new_model(self, text: str) -> dict:
    # 实现新的情感分析模型
    pass
```

## 🔧 配置选项

### 环境变量
```bash
# 数据库路径
DATABASE_PATH=investment_demo.db

# API端口
PORT=8000

# 日志级别
LOG_LEVEL=INFO
```

### 数据库配置
```python
# 修改 database/connection.py
db_path = os.getenv("DATABASE_PATH", "investment_demo.db")
```

## 🐛 故障排除

### 常见问题

1. **依赖安装失败**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

2. **数据库连接错误**
```bash
# 删除旧数据库文件
rm investment_demo.db
# 重新启动服务
python start_demo.py
```

3. **yfinance数据获取失败**
```bash
# 检查网络连接
# 或使用代理设置
```

### 日志查看
```bash
# 查看详细日志
python start_demo.py --log-level debug
```

## 📚 相关资源

- [FastAPI文档](https://fastapi.tiangolo.com/)
- [yfinance文档](https://pypi.org/project/yfinance/)
- [TextBlob文档](https://textblob.readthedocs.io/)
- [VADER情感分析](https://github.com/cjhutto/vaderSentiment)

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

MIT License

---

**🎯 这个演示项目展示了如何构建一个完整的AI驱动的投资分析平台，集成了多智能体协作、实时数据分析和情感分析等先进功能！**
