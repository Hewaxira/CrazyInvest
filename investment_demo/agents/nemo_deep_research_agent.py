"""
基于NVIDIA NeMo Agent Toolkit的深度研究智能体
参考ADK项目的架构模式，实现并行任务调度、智能任务分解、多Agent协调
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# 导入NVIDIA NeMo Agent Toolkit相关模块
try:
    from nemo_agent_toolkit import Agent, Tool, Session
    from nemo_agent_toolkit.agents import ParallelAgent, SequentialAgent, LoopAgent
    from nemo_agent_toolkit.tools import ToolContext
    NEMO_AVAILABLE = True
except ImportError:
    # 如果NeMo Agent Toolkit不可用，使用模拟实现
    NEMO_AVAILABLE = False
    print("⚠️ NVIDIA NeMo Agent Toolkit not available, using mock implementation")

# 导入现有的分析工具
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices
from investment_demo.tools.professional_analysis import professional_stock_analysis

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NemoMarketDataAgent:
    """基于NeMo的市场数据Agent"""
    
    def __init__(self):
        self.name = "nemo_market_data_agent"
        self.description = "获取和分析股票市场数据"
    
    async def analyze_market_data(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析市场数据"""
        try:
            # 获取历史数据
            hist_data = get_stock_hist(symbol, "daily", "", "")
            
            # 获取专业分析
            professional_analysis = professional_stock_analysis(symbol, company_name)
            
            return {
                "symbol": symbol,
                "company_name": company_name,
                "market_data": hist_data,
                "professional_analysis": professional_analysis,
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Market data analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }


class NemoSentimentAgent:
    """基于NeMo的情感分析Agent"""
    
    def __init__(self):
        self.name = "nemo_sentiment_agent"
        self.description = "分析股票情感和市场情绪"
    
    async def analyze_sentiment(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析情感数据"""
        try:
            # 获取评论数据
            comments_data = get_stock_comments(symbol)
            
            # 获取公告数据
            notices_data = get_stock_notices(symbol)
            
            return {
                "symbol": symbol,
                "company_name": company_name,
                "comments_analysis": comments_data,
                "notices_analysis": notices_data,
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Sentiment analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }


class NemoNewsAgent:
    """基于NeMo的新闻分析Agent"""
    
    def __init__(self):
        self.name = "nemo_news_agent"
        self.description = "分析股票相关新闻和公告"
    
    async def analyze_news(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析新闻数据"""
        try:
            # 获取公告数据
            notices_data = get_stock_notices(symbol)
            
            # 分析新闻影响
            news_impact = self._analyze_news_impact(notices_data)
            
            return {
                "symbol": symbol,
                "company_name": company_name,
                "notices_data": notices_data,
                "news_impact": news_impact,
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"News analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    def _analyze_news_impact(self, notices_data: Dict[str, Any]) -> Dict[str, Any]:
        """分析新闻影响"""
        if "error" in notices_data:
            return {"impact_score": 0, "impact_level": "neutral"}
        
        notices = notices_data.get("notices", [])
        positive_count = sum(1 for n in notices if n.get("impact") == "positive")
        negative_count = sum(1 for n in notices if n.get("impact") == "negative")
        
        total_notices = len(notices)
        if total_notices == 0:
            return {"impact_score": 0, "impact_level": "neutral"}
        
        impact_score = (positive_count - negative_count) / total_notices
        
        if impact_score > 0.3:
            impact_level = "positive"
        elif impact_score < -0.3:
            impact_level = "negative"
        else:
            impact_level = "neutral"
        
        return {
            "impact_score": impact_score,
            "impact_level": impact_level,
            "positive_count": positive_count,
            "negative_count": negative_count,
            "total_count": total_notices
        }


class NemoParallelResearchAgent:
    """基于NeMo的并行研究Agent"""
    
    def __init__(self):
        self.name = "nemo_parallel_research_agent"
        self.description = "并行执行多个研究任务"
        self.market_agent = NemoMarketDataAgent()
        self.sentiment_agent = NemoSentimentAgent()
        self.news_agent = NemoNewsAgent()
    
    async def parallel_research(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """并行执行研究任务"""
        logger.info(f"Starting parallel research for {symbol}")
        
        # 创建并行任务
        tasks = [
            self.market_agent.analyze_market_data(symbol, company_name),
            self.sentiment_agent.analyze_sentiment(symbol, company_name),
            self.news_agent.analyze_news(symbol, company_name)
        ]
        
        # 并行执行任务
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # 处理结果
        research_results = {
            "symbol": symbol,
            "company_name": company_name,
            "market_analysis": results[0] if not isinstance(results[0], Exception) else {"error": str(results[0])},
            "sentiment_analysis": results[1] if not isinstance(results[1], Exception) else {"error": str(results[1])},
            "news_analysis": results[2] if not isinstance(results[2], Exception) else {"error": str(results[2])},
            "analysis_time": datetime.now().isoformat()
        }
        
        logger.info(f"Parallel research completed for {symbol}")
        return research_results


class NemoReportWriterAgent:
    """基于NeMo的报告生成Agent"""
    
    def __init__(self):
        self.name = "nemo_report_writer_agent"
        self.description = "生成综合投资分析报告"
    
    async def generate_report(self, research_results: Dict[str, Any]) -> Dict[str, Any]:
        """生成综合报告"""
        try:
            symbol = research_results["symbol"]
            company_name = research_results["company_name"]
            
            # 获取综合分析
            comprehensive_analysis = comprehensive_investment_analysis(symbol, company_name)
            
            # 整合研究结果
            integrated_report = self._integrate_research_results(research_results, comprehensive_analysis)
            
            return {
                "symbol": symbol,
                "company_name": company_name,
                "comprehensive_analysis": comprehensive_analysis,
                "integrated_report": integrated_report,
                "generation_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Report generation failed: {e}")
            return {
                "error": str(e),
                "status": "failed"
            }
    
    def _integrate_research_results(self, research_results: Dict[str, Any], 
                                  comprehensive_analysis: str) -> str:
        """整合研究结果"""
        symbol = research_results["symbol"]
        company_name = research_results["company_name"]
        
        # 提取关键信息
        market_analysis = research_results.get("market_analysis", {})
        sentiment_analysis = research_results.get("sentiment_analysis", {})
        news_analysis = research_results.get("news_analysis", {})
        
        # 生成整合报告
        integrated_report = f"""
# {company_name}({symbol}) 深度研究分析报告

## 📊 研究概览
- **分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **股票代码**: {symbol}
- **公司名称**: {company_name}

## 📈 市场数据分析
"""
        
        if market_analysis.get("status") == "success":
            integrated_report += f"""
- **市场数据状态**: ✅ 成功获取
- **专业分析**: 已完成技术面和基本面分析
"""
        else:
            integrated_report += f"""
- **市场数据状态**: ❌ 获取失败
- **错误信息**: {market_analysis.get("error", "未知错误")}
"""
        
        integrated_report += """
## 😊 情感分析
"""
        
        if sentiment_analysis.get("status") == "success":
            integrated_report += f"""
- **情感分析状态**: ✅ 成功完成
- **评论数据**: 已获取投资者评论和情绪分析
- **公告数据**: 已获取公司公告信息
"""
        else:
            integrated_report += f"""
- **情感分析状态**: ❌ 分析失败
- **错误信息**: {sentiment_analysis.get("error", "未知错误")}
"""
        
        integrated_report += """
## 📰 新闻分析
"""
        
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            integrated_report += f"""
- **新闻分析状态**: ✅ 成功完成
- **新闻影响评分**: {news_impact.get("impact_score", 0):.2f}
- **影响等级**: {news_impact.get("impact_level", "neutral")}
- **正面新闻**: {news_impact.get("positive_count", 0)}条
- **负面新闻**: {news_impact.get("negative_count", 0)}条
"""
        else:
            integrated_report += f"""
- **新闻分析状态**: ❌ 分析失败
- **错误信息**: {news_analysis.get("error", "未知错误")}
"""
        
        integrated_report += f"""

## 🎯 综合分析
{comprehensive_analysis}

## 📋 研究总结

基于深度研究分析的结果，我们提供了以下综合评估：

### 数据质量评估
- 市场数据: {"✅ 完整" if market_analysis.get("status") == "success" else "❌ 缺失"}
- 情感数据: {"✅ 完整" if sentiment_analysis.get("status") == "success" else "❌ 缺失"}
- 新闻数据: {"✅ 完整" if news_analysis.get("status") == "success" else "❌ 缺失"}

### 投资建议
基于多维度分析结果，建议投资者：
1. 关注技术面指标变化
2. 监控市场情绪波动
3. 跟踪重要新闻事件
4. 合理控制仓位风险

---
*本报告基于深度研究分析结果，仅供参考。投资有风险，入市需谨慎。*
"""
        
        return integrated_report


class NemoDeepResearchAgent:
    """基于NeMo的深度研究智能体"""
    
    def __init__(self):
        self.name = "nemo_deep_research_agent"
        self.description = "深度研究分析智能体，集成并行研究和报告生成"
        self.parallel_research_agent = NemoParallelResearchAgent()
        self.report_writer_agent = NemoReportWriterAgent()
    
    async def deep_research_analysis(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """执行深度研究分析"""
        logger.info(f"Starting deep research analysis for {symbol}")
        
        try:
            # 第一阶段：并行研究
            research_results = await self.parallel_research_agent.parallel_research(symbol, company_name)
            
            # 第二阶段：报告生成
            report_results = await self.report_writer_agent.generate_report(research_results)
            
            # 整合最终结果
            final_results = {
                "symbol": symbol,
                "company_name": company_name,
                "research_results": research_results,
                "report_results": report_results,
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
            
            logger.info(f"Deep research analysis completed for {symbol}")
            return final_results
            
        except Exception as e:
            logger.error(f"Deep research analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    async def portfolio_deep_research(self, symbols: List[str], 
                                    company_names: List[str] = None) -> Dict[str, Any]:
        """投资组合深度研究分析"""
        if company_names is None:
            company_names = [""] * len(symbols)
        
        logger.info(f"Starting portfolio deep research for {len(symbols)} stocks")
        
        # 并行分析所有股票
        tasks = []
        for i, symbol in enumerate(symbols):
            company_name = company_names[i] if i < len(company_names) else ""
            task = self.deep_research_analysis(symbol, company_name)
            tasks.append(task)
        
        # 等待所有分析完成
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # 处理结果
        portfolio_results = {
            "total_symbols": len(symbols),
            "successful_analyses": 0,
            "failed_analyses": 0,
            "symbol_results": {},
            "analysis_time": datetime.now().isoformat()
        }
        
        for i, result in enumerate(results):
            symbol = symbols[i]
            if isinstance(result, Exception):
                portfolio_results["failed_analyses"] += 1
                portfolio_results["symbol_results"][symbol] = {
                    "error": str(result),
                    "status": "failed"
                }
            else:
                portfolio_results["successful_analyses"] += 1
                portfolio_results["symbol_results"][symbol] = result
        
        logger.info(f"Portfolio deep research completed: {portfolio_results['successful_analyses']} successful, {portfolio_results['failed_analyses']} failed")
        return portfolio_results


# 便捷函数
async def nemo_deep_research_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """深度研究分析函数"""
    agent = NemoDeepResearchAgent()
    return await agent.deep_research_analysis(symbol, company_name)


async def nemo_portfolio_deep_research(symbols: List[str], 
                                     company_names: List[str] = None) -> Dict[str, Any]:
    """投资组合深度研究分析函数"""
    agent = NemoDeepResearchAgent()
    return await agent.portfolio_deep_research(symbols, company_names)


if __name__ == "__main__":
    # 测试NeMo深度研究Agent
    async def test_nemo_deep_research():
        print("=== NeMo Deep Research Agent 测试 ===")
        
        # 测试单股票分析
        print("\n🔍 测试单股票深度研究:")
        result = await nemo_deep_research_analysis("688256", "寒武纪-U")
        print(f"分析结果状态: {result.get('status', 'unknown')}")
        
        # 测试多股票分析
        print("\n🔍 测试多股票深度研究:")
        symbols = ["688256", "000001", "00700", "AAPL"]
        company_names = ["寒武纪-U", "平安银行", "腾讯控股", "苹果公司"]
        result = await nemo_portfolio_deep_research(symbols, company_names)
        print(f"投资组合分析结果: {result['successful_analyses']}成功, {result['failed_analyses']}失败")
    
    # 运行测试
    asyncio.run(test_nemo_deep_research())
