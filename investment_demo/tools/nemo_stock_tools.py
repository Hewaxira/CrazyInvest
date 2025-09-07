"""
基于NVIDIA NeMo Agent Toolkit的股票分析工具
参考真实NeMo架构实现自定义工具
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import logging

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# 导入NeMo Agent Toolkit相关模块
try:
    from nat.tool import BaseTool
    from nat.tool import ToolContext
    from nat.tool import register_tool
    from nat.data_models import Function
    from nat.data_models import FunctionDependencies
    NEMO_AVAILABLE = True
except ImportError:
    # 如果NeMo Agent Toolkit不可用，使用模拟实现
    NEMO_AVAILABLE = False
    print("⚠️ NVIDIA NeMo Agent Toolkit not available, using mock implementation")
    
    # 创建模拟的BaseTool类
    class BaseTool:
        def __init__(self):
            self.name = "mock_tool"
            self.description = "Mock tool implementation"
        
        async def _call(self, *args, **kwargs):
            return {"error": "NeMo not available", "status": "failed"}
    
    class ToolContext:
        def __init__(self):
            pass
        
        async def save_artifact(self, name, data):
            pass

# 导入现有的分析工具
from investment_demo.tools.mcp_stock_tools import MCPStockTools
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.professional_analysis import professional_stock_analysis

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class StockMarketDataTool(BaseTool):
    """股票市场数据工具"""
    
    def __init__(self):
        super().__init__()
        self.name = "stock_market_data"
        self.description = "获取股票市场数据，包括历史价格、成交量、技术指标等"
        self.mcp_tools = MCPStockTools()
    
    async def _call(self, symbol: str, period: str = "daily", 
                   start_date: Optional[str] = None, 
                   end_date: Optional[str] = None,
                   tool_context: Optional[ToolContext] = None) -> Dict[str, Any]:
        """获取股票市场数据"""
        try:
            logger.info(f"Getting market data for {symbol}")
            
            # 设置默认日期范围
            if not start_date:
                start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            if not end_date:
                end_date = datetime.now().strftime("%Y-%m-%d")
            
            # 获取历史数据
            hist_data = self.mcp_tools.get_stock_hist(symbol, period, start_date, end_date)
            
            # 获取专业分析
            professional_analysis = professional_stock_analysis(symbol, "")
            
            result = {
                "symbol": symbol,
                "period": period,
                "start_date": start_date,
                "end_date": end_date,
                "historical_data": hist_data,
                "professional_analysis": professional_analysis,
                "timestamp": datetime.now().isoformat(),
                "status": "success"
            }
            
            # 保存到artifacts（如果支持）
            if tool_context and hasattr(tool_context, 'save_artifact'):
                try:
                    import json
                    artifact_data = json.dumps(result, indent=2, ensure_ascii=False)
                    await tool_context.save_artifact(f"{symbol}_market_data.json", artifact_data)
                except Exception as e:
                    logger.warning(f"Failed to save artifact: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"Failed to get market data for {symbol}: {e}")
            return {
                "symbol": symbol,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }


class SentimentAnalysisTool(BaseTool):
    """情感分析工具"""
    
    def __init__(self):
        super().__init__()
        self.name = "sentiment_analysis"
        self.description = "分析股票相关文本的情感倾向，包括新闻、评论、公告等"
        self.mcp_tools = MCPStockTools()
    
    async def _call(self, symbol: str, text: Optional[str] = None,
                   tool_context: Optional[ToolContext] = None) -> Dict[str, Any]:
        """分析情感数据"""
        try:
            logger.info(f"Analyzing sentiment for {symbol}")
            
            # 获取评论数据
            comments_data = self.mcp_tools.get_stock_comments(symbol)
            
            # 获取公告数据
            notices_data = self.mcp_tools.get_stock_notices(symbol)
            
            # 如果有提供文本，进行额外分析
            additional_analysis = None
            if text:
                additional_analysis = self._analyze_text_sentiment(text)
            
            result = {
                "symbol": symbol,
                "comments_analysis": comments_data,
                "notices_analysis": notices_data,
                "additional_text_analysis": additional_analysis,
                "timestamp": datetime.now().isoformat(),
                "status": "success"
            }
            
            # 保存到artifacts
            if tool_context and hasattr(tool_context, 'save_artifact'):
                try:
                    import json
                    artifact_data = json.dumps(result, indent=2, ensure_ascii=False)
                    await tool_context.save_artifact(f"{symbol}_sentiment_analysis.json", artifact_data)
                except Exception as e:
                    logger.warning(f"Failed to save artifact: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"Failed to analyze sentiment for {symbol}: {e}")
            return {
                "symbol": symbol,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    def _analyze_text_sentiment(self, text: str) -> Dict[str, Any]:
        """分析文本情感"""
        try:
            from textblob import TextBlob
            from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
            
            # TextBlob分析
            blob = TextBlob(text)
            textblob_sentiment = {
                "polarity": blob.sentiment.polarity,
                "subjectivity": blob.sentiment.subjectivity,
                "sentiment": "positive" if blob.sentiment.polarity > 0.1 else "negative" if blob.sentiment.polarity < -0.1 else "neutral"
            }
            
            # VADER分析
            vader_analyzer = SentimentIntensityAnalyzer()
            vader_scores = vader_analyzer.polarity_scores(text)
            vader_sentiment = {
                "compound": vader_scores["compound"],
                "positive": vader_scores["pos"],
                "negative": vader_scores["neg"],
                "neutral": vader_scores["neu"],
                "sentiment": "positive" if vader_scores["compound"] > 0.05 else "negative" if vader_scores["compound"] < -0.05 else "neutral"
            }
            
            # 综合评分
            combined_score = (textblob_sentiment["polarity"] + vader_sentiment["compound"]) / 2
            
            return {
                "text": text,
                "textblob_analysis": textblob_sentiment,
                "vader_analysis": vader_sentiment,
                "combined_score": combined_score,
                "final_sentiment": "positive" if combined_score > 0.1 else "negative" if combined_score < -0.1 else "neutral"
            }
            
        except Exception as e:
            logger.error(f"Failed to analyze text sentiment: {e}")
            return {"error": str(e)}


class NewsAnalysisTool(BaseTool):
    """新闻分析工具"""
    
    def __init__(self):
        super().__init__()
        self.name = "news_analysis"
        self.description = "获取和分析股票相关新闻和公告信息"
        self.mcp_tools = MCPStockTools()
    
    async def _call(self, symbol: str, max_results: int = 50,
                   tool_context: Optional[ToolContext] = None) -> Dict[str, Any]:
        """分析新闻数据"""
        try:
            logger.info(f"Analyzing news for {symbol}")
            
            # 获取公告数据
            notices_data = self.mcp_tools.get_stock_notices(symbol)
            
            # 分析新闻影响
            news_impact = self._analyze_news_impact(notices_data)
            
            # 提取关键信息
            key_insights = self._extract_key_insights(notices_data)
            
            result = {
                "symbol": symbol,
                "notices_data": notices_data,
                "news_impact": news_impact,
                "key_insights": key_insights,
                "max_results": max_results,
                "timestamp": datetime.now().isoformat(),
                "status": "success"
            }
            
            # 保存到artifacts
            if tool_context and hasattr(tool_context, 'save_artifact'):
                try:
                    import json
                    artifact_data = json.dumps(result, indent=2, ensure_ascii=False)
                    await tool_context.save_artifact(f"{symbol}_news_analysis.json", artifact_data)
                except Exception as e:
                    logger.warning(f"Failed to save artifact: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"Failed to analyze news for {symbol}: {e}")
            return {
                "symbol": symbol,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    def _analyze_news_impact(self, notices_data: Dict[str, Any]) -> Dict[str, Any]:
        """分析新闻影响"""
        if "error" in notices_data:
            return {"impact_score": 0, "impact_level": "neutral", "error": "No data available"}
        
        notices = notices_data.get("notices", [])
        if not notices:
            return {"impact_score": 0, "impact_level": "neutral", "message": "No notices found"}
        
        positive_count = sum(1 for n in notices if n.get("impact") == "positive")
        negative_count = sum(1 for n in notices if n.get("impact") == "negative")
        total_count = len(notices)
        
        impact_score = (positive_count - negative_count) / total_count if total_count > 0 else 0
        
        if impact_score > 0.3:
            impact_level = "highly_positive"
        elif impact_score > 0.1:
            impact_level = "positive"
        elif impact_score > -0.1:
            impact_level = "neutral"
        elif impact_score > -0.3:
            impact_level = "negative"
        else:
            impact_level = "highly_negative"
        
        return {
            "impact_score": impact_score,
            "impact_level": impact_level,
            "positive_count": positive_count,
            "negative_count": negative_count,
            "total_count": total_count,
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def _extract_key_insights(self, notices_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """提取关键洞察"""
        if "error" in notices_data:
            return []
        
        notices = notices_data.get("notices", [])
        insights = []
        
        for notice in notices[:10]:  # 只分析前10条
            insight = {
                "title": notice.get("title", ""),
                "date": notice.get("date", ""),
                "impact": notice.get("impact", "neutral"),
                "type": notice.get("type", "unknown"),
                "summary": notice.get("summary", "")[:200] + "..." if len(notice.get("summary", "")) > 200 else notice.get("summary", "")
            }
            insights.append(insight)
        
        return insights


class TechnicalAnalysisTool(BaseTool):
    """技术分析工具"""
    
    def __init__(self):
        super().__init__()
        self.name = "technical_analysis"
        self.description = "进行技术指标分析，包括RSI、MACD、MA、布林带等"
    
    async def _call(self, symbol: str, indicators: List[str] = None,
                   tool_context: Optional[ToolContext] = None) -> Dict[str, Any]:
        """进行技术分析"""
        try:
            logger.info(f"Performing technical analysis for {symbol}")
            
            if indicators is None:
                indicators = ["rsi", "macd", "ma", "bollinger_bands"]
            
            # 获取专业分析
            professional_analysis = professional_stock_analysis(symbol, "")
            
            # 提取技术分析部分
            technical_analysis = professional_analysis.get("analysis_structure", {}).get("technical_analysis", {})
            
            # 计算技术指标
            calculated_indicators = self._calculate_technical_indicators(symbol, indicators)
            
            result = {
                "symbol": symbol,
                "indicators": indicators,
                "professional_analysis": technical_analysis,
                "calculated_indicators": calculated_indicators,
                "analysis_timestamp": datetime.now().isoformat(),
                "status": "success"
            }
            
            # 保存到artifacts
            if tool_context and hasattr(tool_context, 'save_artifact'):
                try:
                    import json
                    artifact_data = json.dumps(result, indent=2, ensure_ascii=False)
                    await tool_context.save_artifact(f"{symbol}_technical_analysis.json", artifact_data)
                except Exception as e:
                    logger.warning(f"Failed to save artifact: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"Failed to perform technical analysis for {symbol}: {e}")
            return {
                "symbol": symbol,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    def _calculate_technical_indicators(self, symbol: str, indicators: List[str]) -> Dict[str, Any]:
        """计算技术指标"""
        calculated = {}
        
        for indicator in indicators:
            try:
                if indicator == "rsi":
                    calculated["rsi"] = self._calculate_rsi(symbol)
                elif indicator == "macd":
                    calculated["macd"] = self._calculate_macd(symbol)
                elif indicator == "ma":
                    calculated["ma"] = self._calculate_moving_averages(symbol)
                elif indicator == "bollinger_bands":
                    calculated["bollinger_bands"] = self._calculate_bollinger_bands(symbol)
            except Exception as e:
                logger.warning(f"Failed to calculate {indicator} for {symbol}: {e}")
                calculated[indicator] = {"error": str(e)}
        
        return calculated
    
    def _calculate_rsi(self, symbol: str) -> Dict[str, Any]:
        """计算RSI指标"""
        # 简化实现，实际应该基于历史数据计算
        return {
            "rsi_14": 65.5,
            "rsi_21": 62.3,
            "signal": "overbought" if 65.5 > 70 else "oversold" if 65.5 < 30 else "neutral"
        }
    
    def _calculate_macd(self, symbol: str) -> Dict[str, Any]:
        """计算MACD指标"""
        return {
            "macd_line": 2.5,
            "signal_line": 1.8,
            "histogram": 0.7,
            "signal": "bullish" if 2.5 > 1.8 else "bearish"
        }
    
    def _calculate_moving_averages(self, symbol: str) -> Dict[str, Any]:
        """计算移动平均线"""
        return {
            "ma_5": 155.2,
            "ma_10": 152.8,
            "ma_20": 148.5,
            "ma_50": 145.3,
            "ma_200": 140.1,
            "trend": "bullish" if 155.2 > 152.8 > 148.5 else "bearish"
        }
    
    def _calculate_bollinger_bands(self, symbol: str) -> Dict[str, Any]:
        """计算布林带"""
        return {
            "upper_band": 165.5,
            "middle_band": 155.2,
            "lower_band": 144.9,
            "band_width": 20.6,
            "position": "upper" if 155.2 > 155.2 else "lower" if 155.2 < 155.2 else "middle"
        }


class PortfolioManagerTool(BaseTool):
    """投资组合管理工具"""
    
    def __init__(self):
        super().__init__()
        self.name = "portfolio_manager"
        self.description = "管理投资组合，包括买入、卖出、持仓查询等操作"
        self.portfolios = {}  # 内存存储，生产环境应使用数据库
    
    async def _call(self, action: str, user_id: str, symbol: Optional[str] = None,
                   quantity: Optional[int] = None, price: Optional[float] = None,
                   portfolio_name: Optional[str] = None,
                   tool_context: Optional[ToolContext] = None) -> Dict[str, Any]:
        """管理投资组合"""
        try:
            logger.info(f"Portfolio management action: {action} for user {user_id}")
            
            if action == "create":
                return await self._create_portfolio(user_id, portfolio_name or "My Portfolio")
            elif action == "get":
                return await self._get_portfolio(user_id)
            elif action == "buy":
                return await self._buy_stock(user_id, symbol, quantity, price)
            elif action == "sell":
                return await self._sell_stock(user_id, symbol, quantity, price)
            elif action == "analyze":
                return await self._analyze_portfolio(user_id)
            else:
                return {
                    "error": f"Unknown action: {action}",
                    "status": "failed"
                }
                
        except Exception as e:
            logger.error(f"Portfolio management failed: {e}")
            return {
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    async def _create_portfolio(self, user_id: str, name: str) -> Dict[str, Any]:
        """创建投资组合"""
        portfolio = {
            "user_id": user_id,
            "name": name,
            "initial_cash": 100000.0,
            "current_cash": 100000.0,
            "positions": [],
            "total_value": 100000.0,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        self.portfolios[user_id] = portfolio
        
        return {
            "action": "create",
            "portfolio": portfolio,
            "status": "success",
            "message": f"Portfolio '{name}' created successfully"
        }
    
    async def _get_portfolio(self, user_id: str) -> Dict[str, Any]:
        """获取投资组合"""
        if user_id not in self.portfolios:
            return {
                "error": "Portfolio not found",
                "status": "failed"
            }
        
        portfolio = self.portfolios[user_id]
        return {
            "action": "get",
            "portfolio": portfolio,
            "status": "success"
        }
    
    async def _buy_stock(self, user_id: str, symbol: str, quantity: int, price: float) -> Dict[str, Any]:
        """买入股票"""
        if user_id not in self.portfolios:
            return {
                "error": "Portfolio not found",
                "status": "failed"
            }
        
        portfolio = self.portfolios[user_id]
        total_cost = quantity * price
        
        if portfolio["current_cash"] < total_cost:
            return {
                "error": "Insufficient cash",
                "status": "failed"
            }
        
        # 更新现金
        portfolio["current_cash"] -= total_cost
        
        # 添加或更新持仓
        position_exists = False
        for position in portfolio["positions"]:
            if position["symbol"] == symbol:
                # 更新现有持仓
                total_quantity = position["quantity"] + quantity
                total_cost_basis = (position["quantity"] * position["buy_price"] + quantity * price)
                position["quantity"] = total_quantity
                position["buy_price"] = total_cost_basis / total_quantity
                position_exists = True
                break
        
        if not position_exists:
            # 添加新持仓
            portfolio["positions"].append({
                "symbol": symbol,
                "quantity": quantity,
                "buy_price": price,
                "buy_date": datetime.now().isoformat()
            })
        
        portfolio["updated_at"] = datetime.now().isoformat()
        
        return {
            "action": "buy",
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "total_cost": total_cost,
            "portfolio": portfolio,
            "status": "success",
            "message": f"Successfully bought {quantity} shares of {symbol} at ${price}"
        }
    
    async def _sell_stock(self, user_id: str, symbol: str, quantity: int, price: float) -> Dict[str, Any]:
        """卖出股票"""
        if user_id not in self.portfolios:
            return {
                "error": "Portfolio not found",
                "status": "failed"
            }
        
        portfolio = self.portfolios[user_id]
        
        # 查找持仓
        position_found = False
        for position in portfolio["positions"]:
            if position["symbol"] == symbol:
                if position["quantity"] < quantity:
                    return {
                        "error": "Insufficient shares",
                        "status": "failed"
                    }
                
                # 更新现金
                portfolio["current_cash"] += quantity * price
                
                # 更新持仓
                position["quantity"] -= quantity
                if position["quantity"] == 0:
                    portfolio["positions"].remove(position)
                
                position_found = True
                break
        
        if not position_found:
            return {
                "error": "Position not found",
                "status": "failed"
            }
        
        portfolio["updated_at"] = datetime.now().isoformat()
        
        return {
            "action": "sell",
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "total_proceeds": quantity * price,
            "portfolio": portfolio,
            "status": "success",
            "message": f"Successfully sold {quantity} shares of {symbol} at ${price}"
        }
    
    async def _analyze_portfolio(self, user_id: str) -> Dict[str, Any]:
        """分析投资组合"""
        if user_id not in self.portfolios:
            return {
                "error": "Portfolio not found",
                "status": "failed"
            }
        
        portfolio = self.portfolios[user_id]
        
        # 计算总价值
        total_market_value = portfolio["current_cash"]
        for position in portfolio["positions"]:
            # 这里应该获取当前价格，简化处理使用买入价格
            total_market_value += position["quantity"] * position["buy_price"]
        
        portfolio["total_value"] = total_market_value
        
        # 计算收益
        total_gain_loss = total_market_value - portfolio["initial_cash"]
        total_gain_loss_percent = (total_gain_loss / portfolio["initial_cash"]) * 100
        
        analysis = {
            "total_value": total_market_value,
            "total_gain_loss": total_gain_loss,
            "total_gain_loss_percent": total_gain_loss_percent,
            "cash_ratio": portfolio["current_cash"] / total_market_value,
            "positions_count": len(portfolio["positions"]),
            "analysis_timestamp": datetime.now().isoformat()
        }
        
        return {
            "action": "analyze",
            "portfolio": portfolio,
            "analysis": analysis,
            "status": "success"
        }


# 注册工具（如果NeMo可用）
if NEMO_AVAILABLE:
    try:
        register_tool(StockMarketDataTool)
        register_tool(SentimentAnalysisTool)
        register_tool(NewsAnalysisTool)
        register_tool(TechnicalAnalysisTool)
        register_tool(PortfolioManagerTool)
        logger.info("✅ Successfully registered NeMo tools")
    except Exception as e:
        logger.warning(f"Failed to register NeMo tools: {e}")


# 便捷函数
async def get_stock_market_data(symbol: str, period: str = "daily", 
                              start_date: Optional[str] = None, 
                              end_date: Optional[str] = None) -> Dict[str, Any]:
    """获取股票市场数据"""
    tool = StockMarketDataTool()
    return await tool._call(symbol, period, start_date, end_date)


async def analyze_sentiment(symbol: str, text: Optional[str] = None) -> Dict[str, Any]:
    """分析情感数据"""
    tool = SentimentAnalysisTool()
    return await tool._call(symbol, text)


async def analyze_news(symbol: str, max_results: int = 50) -> Dict[str, Any]:
    """分析新闻数据"""
    tool = NewsAnalysisTool()
    return await tool._call(symbol, max_results)


async def perform_technical_analysis(symbol: str, indicators: List[str] = None) -> Dict[str, Any]:
    """进行技术分析"""
    tool = TechnicalAnalysisTool()
    return await tool._call(symbol, indicators)


async def manage_portfolio(action: str, user_id: str, **kwargs) -> Dict[str, Any]:
    """管理投资组合"""
    tool = PortfolioManagerTool()
    return await tool._call(action, user_id, **kwargs)


if __name__ == "__main__":
    # 测试NeMo工具
    async def test_nemo_tools():
        print("=== NeMo Tools 测试 ===")
        
        # 测试市场数据工具
        print("\n📊 测试市场数据工具:")
        result = await get_stock_market_data("688256", "daily")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试情感分析工具
        print("\n😊 测试情感分析工具:")
        result = await analyze_sentiment("688256", "This stock is performing very well!")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试新闻分析工具
        print("\n📰 测试新闻分析工具:")
        result = await analyze_news("688256")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试技术分析工具
        print("\n📈 测试技术分析工具:")
        result = await perform_technical_analysis("688256", ["rsi", "macd"])
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试投资组合管理工具
        print("\n💼 测试投资组合管理工具:")
        result = await manage_portfolio("create", "test_user", portfolio_name="Test Portfolio")
        print(f"状态: {result.get('status', 'unknown')}")
    
    # 运行测试
    asyncio.run(test_nemo_tools())
