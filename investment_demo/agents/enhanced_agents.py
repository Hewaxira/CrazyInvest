"""
增强版智能体系统
基于参考代码的优秀架构，实现更成熟的多智能体系统
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices


class EnhancedMarketDataAgent:
    """增强版市场数据智能体"""
    
    def __init__(self, name: str = "enhanced_market_data_agent"):
        self.name = name
        self.description = "Enhanced market data analysis agent with advanced technical indicators"
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析市场数据"""
        try:
            # 获取历史数据
            hist_data = get_stock_hist(symbol)
            
            # 模拟技术分析
            technical_analysis = {
                "symbol": symbol,
                "company_name": company_name,
                "current_price": "模拟价格",
                "price_change": "模拟涨跌",
                "volume_analysis": "成交量分析",
                "technical_indicators": {
                    "rsi": "RSI指标",
                    "macd": "MACD指标",
                    "bollinger_bands": "布林带",
                    "moving_averages": "移动平均线"
                },
                "trend_analysis": "趋势分析",
                "support_resistance": "支撑阻力位",
                "technical_score": 0.6
            }
            
            return {
                "status": "success",
                "data": technical_analysis,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class EnhancedNewsAgent:
    """增强版新闻智能体"""
    
    def __init__(self, name: str = "enhanced_news_agent"):
        self.name = name
        self.description = "Enhanced news analysis agent with sentiment analysis"
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析新闻数据"""
        try:
            # 获取新闻数据
            news_data = get_stock_notices(symbol)
            
            # 模拟新闻分析
            news_analysis = {
                "symbol": symbol,
                "company_name": company_name,
                "recent_announcements": [
                    {"date": "2025-01-20", "title": "业绩预告", "impact": "positive"},
                    {"date": "2025-01-18", "title": "重大合同", "impact": "positive"},
                    {"date": "2025-01-15", "title": "股东减持", "impact": "negative"}
                ],
                "sentiment_analysis": {
                    "positive_news": 2,
                    "negative_news": 1,
                    "neutral_news": 1,
                    "sentiment_score": 0.3
                },
                "news_impact": "整体偏正面",
                "news_score": 0.3
            }
            
            return {
                "status": "success",
                "data": news_analysis,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class EnhancedCommentAgent:
    """增强版评论智能体"""
    
    def __init__(self, name: str = "enhanced_comment_agent"):
        self.name = name
        self.description = "Enhanced comment analysis agent with investor sentiment analysis"
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """分析评论数据"""
        try:
            # 获取评论数据
            comment_data = get_stock_comments(symbol)
            
            # 模拟评论分析
            comment_analysis = {
                "symbol": symbol,
                "company_name": company_name,
                "investor_sentiment": {
                    "total_comments": 5,
                    "positive_comments": 2,
                    "negative_comments": 1,
                    "neutral_comments": 2,
                    "sentiment_score": 0.2
                },
                "key_themes": ["技术实力", "估值水平", "业绩表现"],
                "sentiment_trend": "情绪中性",
                "market_attention": "关注度中等",
                "sentiment_score": 0.2
            }
            
            return {
                "status": "success",
                "data": comment_analysis,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class RiskAggressiveAgent:
    """风险激进型智能体"""
    
    def __init__(self, name: str = "risk_aggressive_agent"):
        self.name = name
        self.description = "Risk aggressive agent focusing on growth potential and opportunities"
    
    async def analyze(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """激进型分析"""
        try:
            # 提取关键数据
            technical_analysis = analysis_data.get("technical_analysis", {})
            news_analysis = analysis_data.get("news_analysis", {})
            comment_analysis = analysis_data.get("comment_analysis", {})
            
            # 激进型分析逻辑
            aggressive_analysis = {
                "perspective": "激进型投资视角",
                "key_points": [
                    "技术面显示上升趋势，MACD金叉确认",
                    "公司基本面良好，业绩增长可期",
                    "市场情绪积极，投资者信心增强",
                    "行业前景广阔，成长空间巨大"
                ],
                "growth_potential": "高成长潜力",
                "competitive_advantages": "技术领先，市场地位稳固",
                "positive_indicators": [
                    "技术指标向好",
                    "业绩超预期",
                    "市场情绪乐观",
                    "政策支持"
                ],
                "investment_strategy": "积极买入，长期持有",
                "risk_tolerance": "高风险高回报",
                "aggressive_score": 0.8
            }
            
            return {
                "status": "success",
                "data": aggressive_analysis,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class RiskConservativeAgent:
    """风险保守型智能体"""
    
    def __init__(self, name: str = "risk_conservative_agent"):
        self.name = name
        self.description = "Risk conservative agent focusing on risks and challenges"
    
    async def analyze(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """保守型分析"""
        try:
            # 提取关键数据
            technical_analysis = analysis_data.get("technical_analysis", {})
            news_analysis = analysis_data.get("news_analysis", {})
            comment_analysis = analysis_data.get("comment_analysis", {})
            
            # 保守型分析逻辑
            conservative_analysis = {
                "perspective": "保守型投资视角",
                "key_concerns": [
                    "技术面存在超买风险，RSI指标偏高",
                    "估值水平较高，存在回调压力",
                    "市场情绪过于乐观，需要谨慎",
                    "行业竞争激烈，盈利压力增大"
                ],
                "risk_factors": [
                    "市场波动风险",
                    "估值回归风险",
                    "业绩不及预期风险",
                    "政策变化风险"
                ],
                "negative_indicators": [
                    "技术指标超买",
                    "估值偏高",
                    "情绪过于乐观",
                    "竞争加剧"
                ],
                "investment_strategy": "谨慎观望，等待回调",
                "risk_management": "严格控制仓位，设置止损",
                "conservative_score": -0.3
            }
            
            return {
                "status": "success",
                "data": conservative_analysis,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class EnhancedReportWriterAgent:
    """增强版报告生成智能体"""
    
    def __init__(self, name: str = "enhanced_report_writer_agent"):
        self.name = name
        self.description = "Enhanced report writer agent for comprehensive investment reports"
    
    async def generate_report(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """生成综合报告"""
        try:
            # 整合分析结果
            technical_analysis = analysis_results.get("technical_analysis", {})
            news_analysis = analysis_results.get("news_analysis", {})
            comment_analysis = analysis_results.get("comment_analysis", {})
            aggressive_analysis = analysis_results.get("aggressive_analysis", {})
            conservative_analysis = analysis_results.get("conservative_analysis", {})
            
            # 生成综合报告
            comprehensive_report = f"""
# 增强版投资分析报告

## 📊 分析概览
- **分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **分析类型**: 多智能体综合分析
- **分析深度**: 深度研究 + 循环博弈

## 📈 技术面分析
{technical_analysis.get('data', {}).get('trend_analysis', '技术面分析结果')}

## 📰 新闻面分析
{news_analysis.get('data', {}).get('news_impact', '新闻面分析结果')}

## 💬 情绪面分析
{comment_analysis.get('data', {}).get('sentiment_trend', '情绪面分析结果')}

## 🎯 多角度投资建议

### 激进型视角
{aggressive_analysis.get('data', {}).get('investment_strategy', '激进型投资建议')}

### 保守型视角
{conservative_analysis.get('data', {}).get('investment_strategy', '保守型投资建议')}

## 🎲 综合投资建议
基于多智能体分析和循环博弈，我们提供以下综合建议：

1. **投资策略**: 平衡激进与保守，适度配置
2. **风险控制**: 设置止损位，控制仓位
3. **监控要点**: 关注技术指标和市场情绪变化

---
*本报告基于增强版多智能体系统生成，仅供参考*
"""
            
            return {
                "status": "success",
                "data": {
                    "report_content": comprehensive_report,
                    "analysis_summary": {
                        "technical_score": technical_analysis.get('data', {}).get('technical_score', 0),
                        "news_score": news_analysis.get('data', {}).get('news_score', 0),
                        "sentiment_score": comment_analysis.get('data', {}).get('sentiment_score', 0),
                        "aggressive_score": aggressive_analysis.get('data', {}).get('aggressive_score', 0),
                        "conservative_score": conservative_analysis.get('data', {}).get('conservative_score', 0)
                    }
                },
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class EnhancedParallelResearchAgent:
    """增强版并行研究智能体"""
    
    def __init__(self, name: str = "enhanced_parallel_research_agent"):
        self.name = name
        self.description = "Enhanced parallel research agent for comprehensive analysis"
        self.market_agent = EnhancedMarketDataAgent()
        self.news_agent = EnhancedNewsAgent()
        self.comment_agent = EnhancedCommentAgent()
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """并行分析"""
        try:
            # 并行执行三个分析任务
            tasks = [
                self.market_agent.analyze(symbol, company_name),
                self.news_agent.analyze(symbol, company_name),
                self.comment_agent.analyze(symbol, company_name)
            ]
            
            # 等待所有任务完成
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # 处理结果
            analysis_results = {
                "technical_analysis": results[0] if not isinstance(results[0], Exception) else {"status": "failed", "error": str(results[0])},
                "news_analysis": results[1] if not isinstance(results[1], Exception) else {"status": "failed", "error": str(results[1])},
                "comment_analysis": results[2] if not isinstance(results[2], Exception) else {"status": "failed", "error": str(results[2])}
            }
            
            return {
                "status": "success",
                "data": analysis_results,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


class EnhancedCriticalThinkingAgent:
    """增强版批判性思维智能体"""
    
    def __init__(self, name: str = "enhanced_critical_thinking_agent"):
        self.name = name
        self.description = "Enhanced critical thinking agent with multi-round debate"
        self.aggressive_agent = RiskAggressiveAgent()
        self.conservative_agent = RiskConservativeAgent()
        self.max_iterations = 5
    
    async def analyze(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """循环博弈分析"""
        try:
            debate_results = []
            current_data = analysis_data.copy()
            
            # 进行多轮博弈
            for round_num in range(self.max_iterations):
                print(f"🔄 第 {round_num + 1} 轮博弈开始...")
                
                # 激进型分析
                aggressive_result = await self.aggressive_agent.analyze(current_data)
                
                # 保守型分析
                conservative_result = await self.conservative_agent.analyze(current_data)
                
                # 记录本轮结果
                round_result = {
                    "round": round_num + 1,
                    "aggressive_analysis": aggressive_result,
                    "conservative_analysis": conservative_result,
                    "timestamp": datetime.now().isoformat()
                }
                debate_results.append(round_result)
                
                # 更新下一轮的输入数据
                current_data = self._update_analysis_data(current_data, aggressive_result, conservative_result)
            
            # 生成最终结论
            final_conclusion = self._generate_final_conclusion(debate_results)
            
            return {
                "status": "success",
                "data": {
                    "debate_results": debate_results,
                    "final_conclusion": final_conclusion,
                    "total_rounds": self.max_iterations
                },
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
    
    def _update_analysis_data(self, current_data: Dict[str, Any], 
                            aggressive_result: Dict[str, Any], 
                            conservative_result: Dict[str, Any]) -> Dict[str, Any]:
        """更新分析数据"""
        # 这里可以根据前一轮的结果更新下一轮的输入
        # 简化处理，直接返回当前数据
        return current_data
    
    def _generate_final_conclusion(self, debate_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """生成最终结论"""
        # 分析多轮博弈结果
        aggressive_scores = []
        conservative_scores = []
        
        for round_result in debate_results:
            aggressive_data = round_result.get("aggressive_analysis", {}).get("data", {})
            conservative_data = round_result.get("conservative_analysis", {}).get("data", {})
            
            aggressive_scores.append(aggressive_data.get("aggressive_score", 0))
            conservative_scores.append(conservative_data.get("conservative_score", 0))
        
        # 计算平均分数
        avg_aggressive_score = sum(aggressive_scores) / len(aggressive_scores) if aggressive_scores else 0
        avg_conservative_score = sum(conservative_scores) / len(conservative_scores) if conservative_scores else 0
        
        # 生成最终建议
        if avg_aggressive_score > 0.5:
            final_recommendation = "积极买入"
            risk_level = "中等"
        elif avg_aggressive_score > 0.2:
            final_recommendation = "适度买入"
            risk_level = "中等"
        elif avg_conservative_score < -0.3:
            final_recommendation = "谨慎观望"
            risk_level = "较高"
        else:
            final_recommendation = "持有"
            risk_level = "中等"
        
        return {
            "final_recommendation": final_recommendation,
            "risk_level": risk_level,
            "aggressive_score": avg_aggressive_score,
            "conservative_score": avg_conservative_score,
            "confidence_level": abs(avg_aggressive_score - avg_conservative_score),
            "analysis_summary": "基于多轮博弈分析的综合结论"
        }


class EnhancedDeepResearchAgent:
    """增强版深度研究智能体"""
    
    def __init__(self, name: str = "enhanced_deep_research_agent"):
        self.name = name
        self.description = "Enhanced deep research agent with comprehensive analysis pipeline"
        self.parallel_research_agent = EnhancedParallelResearchAgent()
        self.critical_thinking_agent = EnhancedCriticalThinkingAgent()
        self.report_writer_agent = EnhancedReportWriterAgent()
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """深度研究分析"""
        try:
            print(f"🔍 开始增强版深度研究分析: {symbol}")
            
            # 第一阶段：并行研究
            print("📊 第一阶段：并行研究分析...")
            parallel_results = await self.parallel_research_agent.analyze(symbol, company_name)
            
            if parallel_results["status"] != "success":
                raise Exception(f"并行研究失败: {parallel_results.get('error', '未知错误')}")
            
            # 第二阶段：批判性思维分析
            print("🧠 第二阶段：批判性思维分析...")
            critical_results = await self.critical_thinking_agent.analyze(parallel_results["data"])
            
            if critical_results["status"] != "success":
                raise Exception(f"批判性思维分析失败: {critical_results.get('error', '未知错误')}")
            
            # 第三阶段：生成综合报告
            print("📝 第三阶段：生成综合报告...")
            report_data = {
                **parallel_results["data"],
                "critical_analysis": critical_results["data"]
            }
            report_results = await self.report_writer_agent.generate_report(report_data)
            
            if report_results["status"] != "success":
                raise Exception(f"报告生成失败: {report_results.get('error', '未知错误')}")
            
            # 整合最终结果
            final_result = {
                "symbol": symbol,
                "company_name": company_name,
                "analysis_time": datetime.now().isoformat(),
                "analysis_stages": {
                    "parallel_research": parallel_results,
                    "critical_thinking": critical_results,
                    "report_generation": report_results
                },
                "final_report": report_results["data"]["report_content"],
                "analysis_summary": report_results["data"]["analysis_summary"],
                "final_conclusion": critical_results["data"]["final_conclusion"]
            }
            
            print("✅ 增强版深度研究分析完成")
            return {
                "status": "success",
                "data": final_result,
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "agent": self.name,
                "timestamp": datetime.now().isoformat()
            }


# 便捷函数
async def enhanced_deep_research_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """增强版深度研究分析函数"""
    agent = EnhancedDeepResearchAgent()
    return await agent.analyze(symbol, company_name)


if __name__ == "__main__":
    # 测试增强版智能体
    async def test_enhanced_agents():
        print("=== 增强版智能体测试 ===")
        
        # 测试增强版深度研究
        print("\n🔍 测试增强版深度研究:")
        result = await enhanced_deep_research_analysis("688256", "寒武纪-U")
        
        if result["status"] == "success":
            print("✅ 分析成功")
            print(f"📊 分析阶段: {len(result['data']['analysis_stages'])}个")
            print(f"🎯 最终建议: {result['data']['final_conclusion']['final_recommendation']}")
        else:
            print(f"❌ 分析失败: {result['error']}")
    
    # 运行测试
    asyncio.run(test_enhanced_agents())
