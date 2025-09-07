#!/usr/bin/env python3
"""
集成投资分析系统 - FastAPI应用
整合专业分析工具和之前的investment agent功能
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import uvicorn
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 导入专业分析工具
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices
from investment_demo.tools.professional_analysis import professional_stock_analysis
# 移除旧的导入
from investment_demo.agents.enhanced_agents import enhanced_deep_research_analysis

# 导入基于NeMo的新Agent
from investment_demo.agents.nemo_deep_research_agent import nemo_deep_research_analysis, nemo_portfolio_deep_research
from investment_demo.agents.nemo_critical_thinking_agent import nemo_critical_thinking_analysis

# 导入基于真实NeMo Agent Toolkit的工作流运行器
from investment_demo.nemo_workflow_runner import (
    run_basic_investment_analysis,
    run_deep_research_analysis,
    run_portfolio_management,
    run_critical_thinking_analysis
)

# 导入综合投资组合分析智能体
from investment_demo.agents.comprehensive_portfolio_agent import comprehensive_portfolio_analysis

# 导入核心智能体
from investment_demo.agents.portfolio_agent import PortfolioAgent
from investment_demo.agents.deep_research_agent import DeepResearchAgent

# 创建FastAPI应用
app = FastAPI(
    title="集成投资分析系统",
    description="AI驱动的全球投资分析平台，支持A股、港股、美股",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据模型
class PortfolioRequest(BaseModel):
    user_id: str
    name: str
    initial_cash: float = 100000.0

class TradeRequest(BaseModel):
    action: str  # "buy" or "sell"
    symbol: str
    quantity: int
    price: float

class SentimentAnalysisRequest(BaseModel):
    texts: List[str]
    symbol: str

class AnalysisRequest(BaseModel):
    symbol: str
    company_name: Optional[str] = ""
    analysis_type: str = "comprehensive"

# 内存存储（生产环境应使用数据库）
portfolios = {}
market_data_cache = {}

@app.get("/", response_class=HTMLResponse)
async def root():
    """主页"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>集成投资分析系统</title>
        <meta charset="utf-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #2c3e50; text-align: center; }
            .feature { margin: 20px 0; padding: 20px; background: #ecf0f1; border-radius: 5px; }
            .endpoint { background: #3498db; color: white; padding: 5px 10px; border-radius: 3px; font-family: monospace; }
            .description { margin-top: 10px; color: #7f8c8d; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 集成投资分析系统</h1>
            <p style="text-align: center; color: #7f8c8d; font-size: 18px;">
                AI驱动的全球投资分析平台，支持A股、港股、美股
            </p>
            
            <div class="feature">
                <h3>📊 专业分析功能</h3>
                <div class="endpoint">GET /comprehensive-analysis/{symbol}</div>
                <div class="description">获取股票的综合投资分析报告，包括技术面、基本面、情绪面、新闻面分析</div>
                
                <div class="endpoint">GET /professional-analysis/{symbol}</div>
                <div class="description">获取专业的股票分析报告，支持A股、港股、美股</div>
                
                <div class="endpoint">GET /deep-research/{symbol}</div>
                <div class="description">🚀 深度研究分析 - 并行执行多个分析任务，提供最全面的投资分析</div>
                
                <div class="endpoint">POST /deep-research/portfolio</div>
                <div class="description">🎯 投资组合深度研究 - 同时分析多只股票，生成综合投资建议</div>
                
                <div class="endpoint">GET /enhanced-deep-research/{symbol}</div>
                <div class="description">🚀 增强版深度研究 - 包含循环博弈的批判性思维分析，提供最专业的投资建议</div>
                
                <div class="endpoint">GET /nemo-deep-research/{symbol}</div>
                <div class="description">🤖 基于NVIDIA NeMo Agent Toolkit的深度研究分析</div>
                
                <div class="endpoint">POST /nemo-portfolio-deep-research</div>
                <div class="description">🎯 基于NeMo的投资组合深度研究 - 并行分析多只股票</div>
                
                <div class="endpoint">POST /nemo-critical-thinking</div>
                <div class="description">🧠 基于NeMo的批判性思维分析 - 多轮博弈决策</div>
                
                <div class="endpoint">GET /nemo-workflow/basic-analysis/{symbol}</div>
                <div class="description">🚀 真实NeMo工作流基础分析 - 使用官方NeMo Agent Toolkit</div>
                
                <div class="endpoint">GET /nemo-workflow/deep-research/{symbol}</div>
                <div class="description">🔍 真实NeMo工作流深度研究 - 官方NeMo架构实现</div>
                
                <div class="endpoint">POST /nemo-workflow/portfolio-management</div>
                <div class="description">💼 真实NeMo工作流投资组合管理 - 完整NeMo生态</div>
                
                <div class="endpoint">GET /nemo-workflow/critical-thinking/{symbol}</div>
                <div class="description">🧠 真实NeMo工作流批判性思维 - 官方NeMo多Agent协作</div>
                
                <div class="endpoint">GET /nemo-workflow/status</div>
                <div class="description">📊 NeMo工作流状态检查 - 查看可用工作流和工具</div>
            </div>
            
            <div class="feature">
                <h3>📈 市场数据功能</h3>
                <div class="endpoint">GET /market-data/{symbol}</div>
                <div class="description">获取股票历史数据、技术指标、价格趋势</div>
                
                <div class="endpoint">GET /sentiment-data/{symbol}</div>
                <div class="description">获取投资者评论和情绪分析</div>
                
                <div class="endpoint">GET /news-data/{symbol}</div>
                <div class="description">获取公司公告和新闻分析</div>
            </div>
            
            <div class="feature">
                <h3>💼 投资组合管理</h3>
                <div class="endpoint">POST /portfolio</div>
                <div class="description">创建投资组合</div>
                
                <div class="endpoint">GET /portfolio/{user_id}</div>
                <div class="description">获取投资组合信息</div>
                
                <div class="endpoint">PUT /portfolio/{user_id}</div>
                <div class="description">更新投资组合（买入/卖出）</div>
            </div>
            
            <div class="feature">
                <h3>🔍 情感分析</h3>
                <div class="endpoint">POST /sentiment-analysis</div>
                <div class="description">分析文本情感，支持多模型融合</div>
            </div>
            
            <div style="text-align: center; margin-top: 30px;">
                <a href="/docs" style="background: #e74c3c; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin: 0 10px;">📚 API文档</a>
                <a href="/demo" style="background: #27ae60; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin: 0 10px;">🎯 演示功能</a>
                <a href="/nemo-demo" style="background: #9b59b6; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin: 0 10px;">🤖 NeMo演示</a>
                <a href="/portfolio-demo" style="background: #e67e22; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin: 0 10px;">📊 投资组合演示</a>
                <a href="/deep-report" style="background: #2c3e50; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin: 0 10px;">🚀 深度分析报告</a>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/nemo-demo", response_class=HTMLResponse)
async def nemo_demo():
    """NeMo Agent Toolkit演示页面"""
    try:
        with open("static/nemo_demo.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>NeMo Demo Not Found</title>
        </head>
        <body>
            <h1>NeMo演示页面未找到</h1>
            <p>请确保 static/nemo_demo.html 文件存在</p>
            <a href="/">返回主页</a>
        </body>
        </html>
        """

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "service": "集成投资分析系统",
        "version": "2.0.0",
        "features": [
            "专业投资分析",
            "全球市场支持",
            "投资组合管理",
            "情感分析",
            "MCP工具集成"
        ]
    }

# ==================== 专业分析功能 ====================

@app.get("/comprehensive-analysis/{symbol}")
async def get_comprehensive_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称"),
    analysis_type: str = Query("comprehensive", description="分析类型")
):
    """获取股票的综合投资分析报告"""
    try:
        result = comprehensive_investment_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的综合分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")

@app.get("/deep-research/{symbol}")
async def get_deep_research_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """获取股票的深度研究分析报告"""
    try:
        result = await single_stock_deep_research(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的深度研究分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"深度研究分析失败: {str(e)}")

@app.post("/deep-research/portfolio")
async def get_portfolio_deep_research(
    symbols: List[str],
    company_names: Optional[List[str]] = None
):
    """获取投资组合的深度研究分析报告"""
    try:
        result = await deep_research_analysis(symbols, company_names or [])
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {len(symbols)} 只股票的深度研究分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"投资组合深度研究分析失败: {str(e)}")

@app.get("/enhanced-deep-research/{symbol}")
async def get_enhanced_deep_research_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """获取股票的增强版深度研究分析报告（包含循环博弈）"""
    try:
        result = await enhanced_deep_research_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的增强版深度研究分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"增强版深度研究分析失败: {str(e)}")

# ==================== 基于NeMo Agent Toolkit的新功能 ====================

@app.get("/nemo-deep-research/{symbol}")
async def get_nemo_deep_research_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """获取基于NeMo Agent Toolkit的深度研究分析报告"""
    try:
        result = await nemo_deep_research_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的NeMo深度研究分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo深度研究分析失败: {str(e)}")

@app.post("/nemo-portfolio-deep-research")
async def get_nemo_portfolio_deep_research(
    symbols: List[str],
    company_names: Optional[List[str]] = None
):
    """获取基于NeMo Agent Toolkit的投资组合深度研究分析报告"""
    try:
        result = await nemo_portfolio_deep_research(symbols, company_names or [])
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {len(symbols)} 只股票的NeMo投资组合深度研究分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo投资组合深度研究分析失败: {str(e)}")

@app.post("/comprehensive-portfolio-analysis")
async def get_comprehensive_portfolio_analysis(
    symbols: List[str],
    company_names: Optional[List[str]] = None
):
    """获取综合投资组合分析报告 - 整合所有智能体功能"""
    try:
        result = await comprehensive_portfolio_analysis(symbols, company_names or [])
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {len(symbols)} 只股票的综合投资组合分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"综合投资组合分析失败: {str(e)}")

# 核心API端点 - 参考adk_base-main的工作流

@app.post("/portfolio/add-stocks")
async def add_stocks_to_portfolio(
    stocks: List[Dict[str, Any]]
):
    """添加股票到投资组合 - 参考adk_base-main的PortfolioAgent"""
    try:
        from investment_demo.agents.portfolio_agent import add_stocks_to_portfolio
        result = await add_stocks_to_portfolio(stocks, clear_existing=True)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"添加股票失败: {str(e)}")

@app.post("/portfolio/clear")
async def clear_portfolio_endpoint():
    """清空投资组合"""
    try:
        from investment_demo.agents.portfolio_agent import clear_portfolio
        result = await clear_portfolio()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"清空投资组合失败: {str(e)}")

@app.get("/portfolio")
async def get_portfolio():
    """获取投资组合信息"""
    try:
        from investment_demo.agents.portfolio_agent import get_portfolio_info
        result = await get_portfolio_info()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取投资组合失败: {str(e)}")

@app.post("/portfolio/deep-research")
async def portfolio_deep_research():
    """投资组合深度研究分析 - 参考adk_base-main的Deep_Research_Agent"""
    try:
        from investment_demo.agents.deep_research_agent import analyze_portfolio_deep_research
        result = await analyze_portfolio_deep_research()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"深度研究分析失败: {str(e)}")

@app.post("/nemo-critical-thinking")
async def get_nemo_critical_thinking_analysis(
    research_data: Dict[str, Any]
):
    """获取基于NeMo Agent Toolkit的批判性思维分析报告"""
    try:
        result = await nemo_critical_thinking_analysis(research_data)
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {research_data.get('symbol', 'unknown')} 的NeMo批判性思维分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo批判性思维分析失败: {str(e)}")

# ==================== 基于真实NeMo Agent Toolkit的工作流 ====================

@app.get("/nemo-workflow/basic-analysis/{symbol}")
async def get_nemo_workflow_basic_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """使用真实NeMo Agent Toolkit工作流进行基础投资分析"""
    try:
        result = await run_basic_investment_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功使用NeMo工作流分析 {symbol}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo工作流基础分析失败: {str(e)}")

@app.get("/nemo-workflow/deep-research/{symbol}")
async def get_nemo_workflow_deep_research(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """使用真实NeMo Agent Toolkit工作流进行深度研究分析"""
    try:
        result = await run_deep_research_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功使用NeMo工作流深度研究 {symbol}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo工作流深度研究失败: {str(e)}")

@app.post("/nemo-workflow/portfolio-management")
async def post_nemo_workflow_portfolio_management(
    user_id: str,
    action: str,
    symbol: Optional[str] = None,
    quantity: Optional[int] = None,
    price: Optional[float] = None,
    portfolio_name: Optional[str] = None
):
    """使用真实NeMo Agent Toolkit工作流进行投资组合管理"""
    try:
        kwargs = {}
        if symbol:
            kwargs["symbol"] = symbol
        if quantity:
            kwargs["quantity"] = quantity
        if price:
            kwargs["price"] = price
        if portfolio_name:
            kwargs["portfolio_name"] = portfolio_name
        
        result = await run_portfolio_management(user_id, action, **kwargs)
        return {
            "success": True,
            "data": result,
            "message": f"成功使用NeMo工作流管理投资组合: {action}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo工作流投资组合管理失败: {str(e)}")

@app.get("/nemo-workflow/critical-thinking/{symbol}")
async def get_nemo_workflow_critical_thinking(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """使用真实NeMo Agent Toolkit工作流进行批判性思维分析"""
    try:
        result = await run_critical_thinking_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功使用NeMo工作流批判性思维分析 {symbol}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NeMo工作流批判性思维分析失败: {str(e)}")

@app.get("/nemo-workflow/status")
async def get_nemo_workflow_status():
    """获取NeMo工作流状态"""
    try:
        from investment_demo.nemo_workflow_runner import get_workflow_runner
        runner = get_workflow_runner()
        
        return {
            "success": True,
            "data": {
                "available_workflows": runner.get_available_workflows(),
                "available_tools": runner.get_available_tools(),
                "nemo_available": hasattr(runner, 'runtime') and runner.runtime is not None
            },
            "message": "NeMo工作流状态获取成功"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取NeMo工作流状态失败: {str(e)}")

@app.get("/professional-analysis/{symbol}")
async def get_professional_analysis(
    symbol: str,
    company_name: Optional[str] = Query(None, description="公司名称")
):
    """获取专业的股票分析报告"""
    try:
        result = professional_stock_analysis(symbol, company_name or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的专业分析报告"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")

# ==================== 市场数据功能 ====================

@app.get("/market-data/{symbol}")
async def get_market_data(
    symbol: str,
    period: str = Query("daily", description="数据周期"),
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期")
):
    """获取股票市场数据"""
    try:
        result = get_stock_hist(symbol, period, start_date or "", end_date or "")
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的市场数据"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取市场数据失败: {str(e)}")

@app.get("/sentiment-data/{symbol}")
async def get_sentiment_data(symbol: str):
    """获取股票情感分析数据"""
    try:
        result = get_stock_comments(symbol)
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的情感分析数据"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取情感数据失败: {str(e)}")

@app.get("/news-data/{symbol}")
async def get_news_data(symbol: str):
    """获取股票新闻公告数据"""
    try:
        result = get_stock_notices(symbol)
        return {
            "success": True,
            "data": result,
            "message": f"成功获取 {symbol} 的新闻公告数据"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取新闻数据失败: {str(e)}")

# ==================== 投资组合管理 ====================

@app.post("/portfolio")
async def create_portfolio(request: PortfolioRequest):
    """创建投资组合"""
    try:
        portfolio = {
            "user_id": request.user_id,
            "name": request.name,
            "initial_cash": request.initial_cash,
            "current_cash": request.initial_cash,
            "positions": [],
            "total_value": request.initial_cash,
            "created_at": "2025-01-20T00:00:00",
            "updated_at": "2025-01-20T00:00:00"
        }
        portfolios[request.user_id] = portfolio
        
        return {
            "success": True,
            "data": portfolio,
            "message": f"成功创建投资组合: {request.name}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建投资组合失败: {str(e)}")

@app.get("/portfolio/{user_id}")
async def get_portfolio(user_id: str):
    """获取投资组合"""
    if user_id not in portfolios:
        raise HTTPException(status_code=404, detail="投资组合不存在")
    
    return {
        "success": True,
        "data": portfolios[user_id],
        "message": f"成功获取投资组合: {user_id}"
    }

@app.put("/portfolio/{user_id}")
async def update_portfolio(user_id: str, request: TradeRequest):
    """更新投资组合（买入/卖出）"""
    if user_id not in portfolios:
        raise HTTPException(status_code=404, detail="投资组合不存在")
    
    try:
        portfolio = portfolios[user_id]
        
        if request.action == "buy":
            # 买入逻辑
            total_cost = request.quantity * request.price
            if portfolio["current_cash"] < total_cost:
                raise HTTPException(status_code=400, detail="现金不足")
            
            # 更新现金
            portfolio["current_cash"] -= total_cost
            
            # 添加或更新持仓
            position_exists = False
            for position in portfolio["positions"]:
                if position["symbol"] == request.symbol:
                    # 更新现有持仓
                    total_quantity = position["quantity"] + request.quantity
                    total_cost_basis = (position["quantity"] * position["buy_price"] + 
                                      request.quantity * request.price)
                    position["quantity"] = total_quantity
                    position["buy_price"] = total_cost_basis / total_quantity
                    position_exists = True
                    break
            
            if not position_exists:
                # 添加新持仓
                portfolio["positions"].append({
                    "symbol": request.symbol,
                    "quantity": request.quantity,
                    "buy_price": request.price,
                    "buy_date": "2025-01-20T00:00:00"
                })
        
        elif request.action == "sell":
            # 卖出逻辑
            position_found = False
            for position in portfolio["positions"]:
                if position["symbol"] == request.symbol:
                    if position["quantity"] < request.quantity:
                        raise HTTPException(status_code=400, detail="持仓不足")
                    
                    # 更新现金
                    portfolio["current_cash"] += request.quantity * request.price
                    
                    # 更新持仓
                    position["quantity"] -= request.quantity
                    if position["quantity"] == 0:
                        portfolio["positions"].remove(position)
                    
                    position_found = True
                    break
            
            if not position_found:
                raise HTTPException(status_code=400, detail="未找到该股票持仓")
        
        # 更新总价值
        portfolio["total_value"] = portfolio["current_cash"]
        for position in portfolio["positions"]:
            # 这里应该获取当前价格，简化处理
            portfolio["total_value"] += position["quantity"] * position["buy_price"]
        
        portfolio["updated_at"] = "2025-01-20T00:00:00"
        
        return {
            "success": True,
            "data": portfolio,
            "message": f"成功{request.action} {request.symbol}"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"更新投资组合失败: {str(e)}")

# ==================== 情感分析 ====================

@app.post("/sentiment-analysis")
async def analyze_sentiment(request: SentimentAnalysisRequest):
    """分析文本情感"""
    try:
        # 简化的情感分析
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for text in request.texts:
            text_lower = text.lower()
            if any(word in text_lower for word in ["good", "great", "excellent", "positive", "buy", "strong"]):
                positive_count += 1
            elif any(word in text_lower for word in ["bad", "terrible", "negative", "sell", "weak"]):
                negative_count += 1
            else:
                neutral_count += 1
        
        total = len(request.texts)
        sentiment_score = (positive_count - negative_count) / total if total > 0 else 0
        
        result = {
            "symbol": request.symbol,
            "total_texts": total,
            "positive_count": positive_count,
            "negative_count": negative_count,
            "neutral_count": neutral_count,
            "sentiment_score": round(sentiment_score, 2),
            "dominant_sentiment": "positive" if sentiment_score > 0.1 else "negative" if sentiment_score < -0.1 else "neutral"
        }
        
        return {
            "success": True,
            "data": result,
            "message": f"成功分析 {request.symbol} 的情感"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"情感分析失败: {str(e)}")

# ==================== 演示功能 ====================

@app.get("/demo")
async def demo_page():
    """演示页面"""
    return {
        "message": "集成投资分析系统演示",
        "features": [
            "专业投资分析",
            "全球市场支持",
            "投资组合管理",
            "情感分析",
            "MCP工具集成"
        ],
        "demo_stocks": [
            {"symbol": "688256", "name": "寒武纪-U", "market": "A股"},
            {"symbol": "000001", "name": "平安银行", "market": "A股"},
            {"symbol": "00700", "name": "腾讯控股", "market": "港股"},
            {"symbol": "AAPL", "name": "苹果公司", "market": "美股"}
        ],
        "endpoints": [
            "GET /comprehensive-analysis/{symbol}",
            "GET /professional-analysis/{symbol}",
            "GET /market-data/{symbol}",
            "GET /sentiment-data/{symbol}",
            "GET /news-data/{symbol}",
            "POST /portfolio",
            "GET /portfolio/{user_id}",
            "PUT /portfolio/{user_id}",
            "POST /sentiment-analysis"
        ]
    }

@app.get("/demo/analysis/{symbol}")
async def demo_analysis(symbol: str):
    """演示分析功能"""
    try:
        # 获取综合分析
        comprehensive = comprehensive_investment_analysis(symbol, "")
        
        # 获取市场数据
        market_data = get_stock_hist(symbol)
        
        # 获取情感数据
        sentiment_data = get_stock_comments(symbol)
        
        # 获取新闻数据
        news_data = get_stock_notices(symbol)
        
        return {
            "success": True,
            "data": {
                "comprehensive_analysis": comprehensive,
                "market_data": market_data,
                "sentiment_data": sentiment_data,
                "news_data": news_data
            },
            "message": f"成功获取 {symbol} 的演示分析"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"演示分析失败: {str(e)}")

@app.get("/portfolio-demo", response_class=HTMLResponse)
async def portfolio_demo():
    """投资组合演示页面 - 参考adk_base-main样式"""
    try:
        with open("static/portfolio_demo.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="投资组合演示页面未找到")

@app.get("/deep-report", response_class=HTMLResponse)
async def deep_portfolio_report():
    """深度投资组合分析报告页面"""
    try:
        with open("static/deep_portfolio_report.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="深度分析报告页面未找到")

if __name__ == "__main__":
    print("🚀 启动集成投资分析系统...")
    print("=" * 50)
    print("📊 集成投资分析平台")
    print("🤖 AI驱动的全球投资分析")
    print("=" * 50)
    print()
    print("🌐 API文档: http://localhost:8000/docs")
    print("🔍 健康检查: http://localhost:8000/health")
    print("🎯 演示功能: http://localhost:8000/demo")
    print()
    print("📝 主要功能:")
    print("  • 专业投资分析 (A股、港股、美股)")
    print("  • 投资组合管理")
    print("  • 情感分析")
    print("  • MCP工具集成")
    print()
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
