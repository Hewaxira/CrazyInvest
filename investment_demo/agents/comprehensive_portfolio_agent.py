"""
综合投资组合智能体
整合所有智能体功能，生成最终的综合投资分析报告
包括：市场数据、情感分析、新闻分析、技术分析、批判性思维分析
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

# 导入现有的分析工具和智能体
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.professional_analysis import professional_stock_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices
from investment_demo.agents.nemo_critical_thinking_agent import nemo_critical_thinking_analysis
from .professional_portfolio_report_generator import generate_professional_portfolio_report
from investment_demo.nemo_workflow_runner import (
    run_basic_investment_analysis,
    run_deep_research_analysis,
    run_critical_thinking_analysis
)

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ComprehensivePortfolioAgent:
    """综合投资组合智能体 - 整合所有智能体功能"""
    
    def __init__(self):
        self.name = "comprehensive_portfolio_agent"
        self.description = "综合投资组合分析智能体，整合所有分析功能"
    
    async def comprehensive_portfolio_analysis(self, symbols: List[str], 
                                             company_names: List[str] = None) -> Dict[str, Any]:
        """执行综合投资组合分析"""
        if company_names is None:
            company_names = [""] * len(symbols)
        
        logger.info(f"Starting comprehensive portfolio analysis for {len(symbols)} stocks")
        
        # 第一阶段：并行执行基础分析
        basic_analysis_results = await self._parallel_basic_analysis(symbols, company_names)
        
        # 第二阶段：并行执行深度研究分析
        deep_research_results = await self._parallel_deep_research(symbols, company_names)
        
        # 第三阶段：并行执行批判性思维分析
        critical_thinking_results = await self._parallel_critical_thinking(symbols, company_names)
        
        # 第四阶段：生成综合投资组合报告
        portfolio_report = await self._generate_portfolio_report(
            symbols, company_names, basic_analysis_results, 
            deep_research_results, critical_thinking_results
        )
        
        # 整合最终结果
        final_results = {
            "portfolio_summary": {
                "total_stocks": len(symbols),
                "analysis_timestamp": datetime.now().isoformat(),
                "analysis_type": "comprehensive_portfolio_analysis"
            },
            "basic_analysis_results": basic_analysis_results,
            "deep_research_results": deep_research_results,
            "critical_thinking_results": critical_thinking_results,
            "portfolio_report": portfolio_report,
            "professional_report": portfolio_report.get("professional_report", ""),
            "status": "success"
        }
        
        logger.info(f"Comprehensive portfolio analysis completed for {len(symbols)} stocks")
        return final_results
    
    async def _parallel_basic_analysis(self, symbols: List[str], company_names: List[str]) -> Dict[str, Any]:
        """并行执行基础投资分析"""
        logger.info("Starting parallel basic analysis")
        
        tasks = []
        for i, symbol in enumerate(symbols):
            company_name = company_names[i] if i < len(company_names) else ""
            task = run_basic_investment_analysis(symbol, company_name)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        basic_results = {}
        for i, result in enumerate(results):
            symbol = symbols[i]
            if isinstance(result, Exception):
                basic_results[symbol] = {
                    "error": str(result),
                    "status": "failed"
                }
            else:
                basic_results[symbol] = result
        
        return basic_results
    
    async def _parallel_deep_research(self, symbols: List[str], company_names: List[str]) -> Dict[str, Any]:
        """并行执行深度研究分析"""
        logger.info("Starting parallel deep research analysis")
        
        tasks = []
        for i, symbol in enumerate(symbols):
            company_name = company_names[i] if i < len(company_names) else ""
            task = run_deep_research_analysis(symbol, company_name)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        deep_results = {}
        for i, result in enumerate(results):
            symbol = symbols[i]
            if isinstance(result, Exception):
                deep_results[symbol] = {
                    "error": str(result),
                    "status": "failed"
                }
            else:
                deep_results[symbol] = result
        
        return deep_results
    
    async def _parallel_critical_thinking(self, symbols: List[str], company_names: List[str]) -> Dict[str, Any]:
        """并行执行批判性思维分析"""
        logger.info("Starting parallel critical thinking analysis")
        
        tasks = []
        for i, symbol in enumerate(symbols):
            company_name = company_names[i] if i < len(company_names) else ""
            task = run_critical_thinking_analysis(symbol, company_name)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        critical_results = {}
        for i, result in enumerate(results):
            symbol = symbols[i]
            if isinstance(result, Exception):
                critical_results[symbol] = {
                    "error": str(result),
                    "status": "failed"
                }
            elif isinstance(result, str):
                # 如果结果是字符串，包装成字典格式
                critical_results[symbol] = {
                    "error": "Invalid result format",
                    "result": result,
                    "status": "failed"
                }
            else:
                critical_results[symbol] = result
        
        return critical_results
    
    async def _generate_portfolio_report(self, symbols: List[str], company_names: List[str],
                                       basic_results: Dict[str, Any], deep_results: Dict[str, Any],
                                       critical_results: Dict[str, Any]) -> Dict[str, Any]:
        """生成综合投资组合报告"""
        logger.info("Generating comprehensive portfolio report")
        
        # 分析每只股票的综合表现
        stock_analyses = {}
        portfolio_metrics = {
            "total_stocks": len(symbols),
            "successful_analyses": 0,
            "failed_analyses": 0,
            "overall_sentiment": 0.0,
            "risk_assessment": "medium",
            "portfolio_recommendation": "balanced"
        }
        
        for i, symbol in enumerate(symbols):
            company_name = company_names[i] if i < len(company_names) else ""
            
            # 整合三种分析结果
            stock_analysis = {
                "symbol": symbol,
                "company_name": company_name,
                "basic_analysis": basic_results.get(symbol, {}),
                "deep_research": deep_results.get(symbol, {}),
                "critical_thinking": critical_results.get(symbol, {}),
                "comprehensive_score": 0.0,
                "recommendation": "hold",
                "risk_level": "medium"
            }
            
            # 计算综合得分
            comprehensive_score = self._calculate_comprehensive_score(stock_analysis)
            stock_analysis["comprehensive_score"] = comprehensive_score
            
            # 生成投资建议
            recommendation = self._generate_stock_recommendation(comprehensive_score)
            stock_analysis["recommendation"] = recommendation
            
            # 评估风险等级
            risk_level = self._assess_risk_level(stock_analysis)
            stock_analysis["risk_level"] = risk_level
            
            stock_analyses[symbol] = stock_analysis
            
            # 更新投资组合指标
            if stock_analysis["basic_analysis"].get("status") == "success":
                portfolio_metrics["successful_analyses"] += 1
            else:
                portfolio_metrics["failed_analyses"] += 1
        
        # 计算投资组合整体指标
        portfolio_metrics["overall_sentiment"] = self._calculate_portfolio_sentiment(stock_analyses)
        portfolio_metrics["risk_assessment"] = self._assess_portfolio_risk(stock_analyses)
        portfolio_metrics["portfolio_recommendation"] = self._generate_portfolio_recommendation(stock_analyses)
        
        # 生成投资组合建议
        portfolio_recommendations = self._generate_portfolio_recommendations(stock_analyses, portfolio_metrics)
        
        # 生成专业投资组合报告
        try:
            portfolio_data = {
                "portfolio_summary": {
                    "total_stocks": len(symbols),
                    "analysis_timestamp": datetime.now().isoformat(),
                    "analysis_type": "comprehensive_portfolio_analysis"
                },
                "portfolio_report": {
                    "portfolio_metrics": portfolio_metrics,
                    "stock_analyses": stock_analyses,
                    "portfolio_recommendations": portfolio_recommendations
                }
            }
            
            professional_report = generate_professional_portfolio_report(portfolio_data)
            logger.info("Professional report generated successfully")
        except Exception as e:
            logger.error(f"Failed to generate professional report: {e}")
            professional_report = f"专业报告生成失败: {str(e)}"
        
        return {
            "portfolio_metrics": portfolio_metrics,
            "stock_analyses": stock_analyses,
            "portfolio_recommendations": portfolio_recommendations,
            "professional_report": professional_report,
            "generation_time": datetime.now().isoformat(),
            "status": "success"
        }
    
    def _calculate_comprehensive_score(self, stock_analysis: Dict[str, Any]) -> float:
        """计算股票综合得分"""
        score = 0.0
        weight_count = 0
        
        # 基础分析得分 (权重: 0.3)
        basic_analysis = stock_analysis.get("basic_analysis", {})
        if basic_analysis.get("status") == "success":
            # 从技术分析中提取得分
            technical_analysis = basic_analysis.get("data", {}).get("technical_analysis", {})
            if technical_analysis:
                score += 0.3 * 0.5  # 假设技术分析得分为0.5
                weight_count += 0.3
        
        # 深度研究得分 (权重: 0.4)
        deep_research = stock_analysis.get("deep_research", {})
        if deep_research.get("status") == "success":
            # 从专业分析中提取得分
            professional_analysis = deep_research.get("data", {}).get("professional_analysis", {})
            if professional_analysis:
                overall_score = professional_analysis.get("analysis_structure", {}).get("investment_recommendation", {}).get("overall_score", 0.0)
                score += 0.4 * (overall_score + 1) / 2  # 将-1到1的得分转换为0到1
                weight_count += 0.4
        
        # 批判性思维得分 (权重: 0.3)
        critical_thinking = stock_analysis.get("critical_thinking", {})
        if isinstance(critical_thinking, dict) and critical_thinking.get("status") == "success":
            # 尝试从不同可能的数据结构中提取置信度
            confidence = 0.5  # 默认置信度
            
            # 尝试从final_conclusion中提取
            final_conclusion = critical_thinking.get("data", {}).get("final_conclusion", {})
            if final_conclusion and isinstance(final_conclusion, dict):
                confidence = final_conclusion.get("confidence", 0.5)
            else:
                # 尝试从其他结构中提取
                confidence = critical_thinking.get("confidence", 0.5)
            
            score += 0.3 * confidence
            weight_count += 0.3
        
        # 归一化得分
        if weight_count > 0:
            return score / weight_count
        else:
            return 0.5  # 默认中性得分
    
    def _generate_stock_recommendation(self, score: float) -> str:
        """根据综合得分生成股票投资建议"""
        if score >= 0.7:
            return "strong_buy"
        elif score >= 0.6:
            return "buy"
        elif score >= 0.4:
            return "hold"
        elif score >= 0.3:
            return "sell"
        else:
            return "strong_sell"
    
    def _assess_risk_level(self, stock_analysis: Dict[str, Any]) -> str:
        """评估股票风险等级"""
        # 基于批判性思维分析的风险评估
        critical_thinking = stock_analysis.get("critical_thinking", {})
        if critical_thinking.get("status") == "success":
            final_conclusion = critical_thinking.get("data", {}).get("final_conclusion", {})
            if final_conclusion:
                risk_level = final_conclusion.get("risk_level", "medium")
                return risk_level
        
        # 基于综合得分的风险评估
        score = stock_analysis.get("comprehensive_score", 0.5)
        if score >= 0.7:
            return "low"
        elif score >= 0.4:
            return "medium"
        else:
            return "high"
    
    def _calculate_portfolio_sentiment(self, stock_analyses: Dict[str, Any]) -> float:
        """计算投资组合整体情绪"""
        total_sentiment = 0.0
        count = 0
        
        for symbol, analysis in stock_analyses.items():
            # 从情感分析中提取情绪得分
            basic_analysis = analysis.get("basic_analysis", {})
            if basic_analysis.get("status") == "success":
                sentiment_analysis = basic_analysis.get("data", {}).get("sentiment_analysis", {})
                if sentiment_analysis:
                    # 假设情感分析有情绪得分
                    total_sentiment += 0.5  # 默认中性情绪
                    count += 1
        
        if count > 0:
            return total_sentiment / count
        else:
            return 0.5
    
    def _assess_portfolio_risk(self, stock_analyses: Dict[str, Any]) -> str:
        """评估投资组合整体风险"""
        risk_levels = []
        for symbol, analysis in stock_analyses.items():
            risk_level = analysis.get("risk_level", "medium")
            risk_levels.append(risk_level)
        
        # 如果大部分股票都是高风险，则投资组合风险较高
        high_risk_count = risk_levels.count("high")
        if high_risk_count > len(risk_levels) * 0.5:
            return "high"
        elif high_risk_count > len(risk_levels) * 0.3:
            return "medium"
        else:
            return "low"
    
    def _generate_portfolio_recommendation(self, stock_analyses: Dict[str, Any]) -> str:
        """生成投资组合整体建议"""
        recommendations = []
        for symbol, analysis in stock_analyses.items():
            recommendation = analysis.get("recommendation", "hold")
            recommendations.append(recommendation)
        
        # 统计建议分布
        buy_count = recommendations.count("buy") + recommendations.count("strong_buy")
        sell_count = recommendations.count("sell") + recommendations.count("strong_sell")
        hold_count = recommendations.count("hold")
        
        total = len(recommendations)
        if buy_count > total * 0.6:
            return "aggressive_growth"
        elif sell_count > total * 0.6:
            return "defensive"
        else:
            return "balanced"
    
    def _generate_portfolio_recommendations(self, stock_analyses: Dict[str, Any], 
                                          portfolio_metrics: Dict[str, Any]) -> Dict[str, Any]:
        """生成详细的投资组合建议"""
        recommendations = {
            "portfolio_strategy": "",
            "allocation_suggestions": {},
            "risk_management": {},
            "monitoring_points": [],
            "key_insights": []
        }
        
        # 根据投资组合建议生成策略
        portfolio_recommendation = portfolio_metrics.get("portfolio_recommendation", "balanced")
        
        if portfolio_recommendation == "aggressive_growth":
            recommendations["portfolio_strategy"] = "积极增长策略：重点关注高成长潜力股票，适合风险承受能力较强的投资者"
            recommendations["allocation_suggestions"] = {
                "growth_stocks": "60-70%",
                "value_stocks": "20-30%",
                "defensive_stocks": "10-20%"
            }
        elif portfolio_recommendation == "defensive":
            recommendations["portfolio_strategy"] = "防御性策略：重点关注稳定收益和低风险股票，适合保守型投资者"
            recommendations["allocation_suggestions"] = {
                "defensive_stocks": "60-70%",
                "value_stocks": "20-30%",
                "growth_stocks": "10-20%"
            }
        else:
            recommendations["portfolio_strategy"] = "平衡策略：在增长和稳定之间寻求平衡，适合大多数投资者"
            recommendations["allocation_suggestions"] = {
                "growth_stocks": "40-50%",
                "value_stocks": "30-40%",
                "defensive_stocks": "20-30%"
            }
        
        # 风险管控建议
        risk_level = portfolio_metrics.get("risk_assessment", "medium")
        recommendations["risk_management"] = {
            "overall_risk": risk_level,
            "diversification": "建议保持行业和地区分散化",
            "position_sizing": "单只股票仓位不超过总资产的10-15%",
            "stop_loss": "设置止损位，控制下行风险"
        }
        
        # 监控要点
        recommendations["monitoring_points"] = [
            "定期监控技术指标变化",
            "关注市场情绪和新闻动态",
            "跟踪公司基本面变化",
            "评估投资组合风险暴露"
        ]
        
        # 关键洞察
        recommendations["key_insights"] = [
            f"投资组合包含{portfolio_metrics['total_stocks']}只股票",
            f"成功分析率: {portfolio_metrics['successful_analyses']}/{portfolio_metrics['total_stocks']}",
            f"整体风险等级: {risk_level}",
            f"建议策略: {portfolio_recommendation}"
        ]
        
        return recommendations


# 便捷函数
async def comprehensive_portfolio_analysis(symbols: List[str], 
                                         company_names: List[str] = None) -> Dict[str, Any]:
    """综合投资组合分析函数"""
    agent = ComprehensivePortfolioAgent()
    return await agent.comprehensive_portfolio_analysis(symbols, company_names)


if __name__ == "__main__":
    # 测试综合投资组合分析
    async def test_comprehensive_portfolio_analysis():
        print("=== 综合投资组合分析测试 ===")
        
        symbols = ["688256", "000001", "00700", "AAPL"]
        company_names = ["寒武纪-U", "平安银行", "腾讯控股", "苹果公司"]
        
        result = await comprehensive_portfolio_analysis(symbols, company_names)
        
        print(f"分析状态: {result.get('status', 'unknown')}")
        print(f"投资组合股票数: {result.get('portfolio_summary', {}).get('total_stocks', 0)}")
        print(f"成功分析数: {result.get('portfolio_report', {}).get('portfolio_metrics', {}).get('successful_analyses', 0)}")
        print(f"投资组合建议: {result.get('portfolio_report', {}).get('portfolio_metrics', {}).get('portfolio_recommendation', 'unknown')}")
    
    # 运行测试
    asyncio.run(test_comprehensive_portfolio_analysis())
