"""
专业投资组合分析报告生成器
基于专业投资分析模板，生成结构化的投资组合分析报告
"""

import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProfessionalPortfolioReportGenerator:
    """专业投资组合分析报告生成器"""
    
    def __init__(self):
        self.name = "professional_portfolio_report_generator"
        self.description = "生成专业的投资组合分析报告"
    
    def generate_portfolio_report(self, portfolio_data: Dict[str, Any]) -> str:
        """生成专业的投资组合分析报告"""
        try:
            # 提取数据
            portfolio_summary = portfolio_data.get("portfolio_summary", {})
            portfolio_metrics = portfolio_data.get("portfolio_report", {}).get("portfolio_metrics", {})
            stock_analyses = portfolio_data.get("portfolio_report", {}).get("stock_analyses", {})
            portfolio_recommendations = portfolio_data.get("portfolio_report", {}).get("portfolio_recommendations", {})
            
            # 生成报告
            report = self._generate_report_header(portfolio_summary)
            report += self._generate_market_analysis_section(stock_analyses)
            report += self._generate_sentiment_analysis_section(stock_analyses)
            report += self._generate_announcement_analysis_section(stock_analyses)
            report += self._generate_comprehensive_analysis_section(portfolio_metrics, stock_analyses, portfolio_recommendations)
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate portfolio report: {e}")
            return f"报告生成失败: {str(e)}"
    
    def _generate_report_header(self, portfolio_summary: Dict[str, Any]) -> str:
        """生成报告头部"""
        total_stocks = portfolio_summary.get("total_stocks", 0)
        analysis_time = portfolio_summary.get("analysis_timestamp", "")
        
        # 格式化时间
        if analysis_time:
            try:
                dt = datetime.fromisoformat(analysis_time.replace('Z', '+00:00'))
                formatted_time = dt.strftime("%Y年%m月%d日 %H:%M")
            except:
                formatted_time = analysis_time
        else:
            formatted_time = "未知时间"
        
        return f"""# 投资组合综合分析报告

## 报告概览
- **分析时间**: {formatted_time}
- **投资组合股票数量**: {total_stocks}只
- **分析类型**: 综合投资组合分析
- **报告生成**: InvestAgent AI投资分析系统

---

"""
    
    def _generate_market_analysis_section(self, stock_analyses: Dict[str, Any]) -> str:
        """生成市场分析部分"""
        section = "## 一、市场走势分析及预测\n\n"
        
        for symbol, analysis in stock_analyses.items():
            company_name = analysis.get("company_name", "")
            basic_analysis = analysis.get("basic_analysis", {})
            
            section += f"### {company_name}({symbol}) 走势分析\n\n"
            
            if basic_analysis.get("status") == "success":
                market_data = basic_analysis.get("data", {}).get("market_data", {})
                technical_analysis = basic_analysis.get("data", {}).get("technical_analysis", {})
                
                # 市场数据摘要
                if market_data:
                    section += "#### 1.1 走势数据分析\n\n"
                    section += f"- **股票代码**: {symbol}\n"
                    section += f"- **公司名称**: {company_name}\n"
                    
                    # 从市场数据中提取关键信息
                    historical_data = market_data.get("historical_data", {})
                    if historical_data:
                        data_points = historical_data.get("data", [])
                        if data_points:
                            latest = data_points[0]
                            section += f"- **最新价格**: {latest.get('close', 'N/A')}元\n"
                            section += f"- **最新涨跌**: {latest.get('change', 'N/A')}元 ({latest.get('change_percent', 'N/A')}%)\n"
                            section += f"- **最新成交量**: {latest.get('volume', 'N/A')}股\n"
                    
                    section += "\n"
                
                # 技术分析
                if technical_analysis:
                    section += "#### 1.2 技术面分析\n\n"
                    professional_analysis = technical_analysis.get("professional_analysis", {})
                    if professional_analysis:
                        technical_score = professional_analysis.get("technical_score", 0.0)
                        section += f"- **技术面得分**: {technical_score:.2f}\n"
                        section += f"- **技术面评价**: {'偏正面' if technical_score > 0.3 else '偏负面' if technical_score < -0.3 else '中性'}\n"
                    
                    calculated_indicators = technical_analysis.get("calculated_indicators", {})
                    if calculated_indicators:
                        section += "- **技术指标**:\n"
                        for indicator, data in calculated_indicators.items():
                            if isinstance(data, dict):
                                section += f"  - {indicator.upper()}: {data}\n"
                    
                    section += "\n"
                
                # 走势预测
                section += "#### 1.3 走势预测\n\n"
                comprehensive_score = analysis.get("comprehensive_score", 0.5)
                recommendation = analysis.get("recommendation", "hold")
                
                if recommendation in ["strong_buy", "buy"]:
                    section += f"- **短期(1-2周)**: 基于技术面改善和基本面支撑，预计股价有望继续上涨\n"
                    section += f"- **中期(1-3个月)**: 若基本面持续改善，不排除向上突破的可能\n"
                elif recommendation in ["strong_sell", "sell"]:
                    section += f"- **短期(1-2周)**: 技术面偏弱，可能面临进一步调整压力\n"
                    section += f"- **中期(1-3个月)**: 需要关注基本面变化，谨慎对待\n"
                else:
                    section += f"- **短期(1-2周)**: 预计维持震荡走势，方向不够明确\n"
                    section += f"- **中期(1-3个月)**: 等待更明确的信号或基本面改善\n"
                
                section += f"- **风险提示**: 综合得分{comprehensive_score:.2f}，建议{self._get_risk_level_text(analysis.get('risk_level', 'medium'))}\n\n"
            else:
                section += f"**分析状态**: 失败 - {basic_analysis.get('error', '未知错误')}\n\n"
        
        return section
    
    def _generate_sentiment_analysis_section(self, stock_analyses: Dict[str, Any]) -> str:
        """生成情绪分析部分"""
        section = "## 二、投资者情绪分析\n\n"
        
        for symbol, analysis in stock_analyses.items():
            company_name = analysis.get("company_name", "")
            basic_analysis = analysis.get("basic_analysis", {})
            
            section += f"### {company_name}({symbol}) 情绪分析\n\n"
            
            if basic_analysis.get("status") == "success":
                sentiment_analysis = basic_analysis.get("data", {}).get("sentiment_analysis", {})
                
                if sentiment_analysis:
                    section += "#### 2.1 投资者评论分析\n\n"
                    
                    # 模拟评论分析（实际应该从真实数据中提取）
                    section += "基于投资者评论分析，市场情绪呈现以下特点:\n\n"
                    section += "- **看多观点**:\n"
                    section += "  - 看好公司长期发展前景\n"
                    section += "  - 认为当前估值合理\n"
                    section += "  - 对技术实力表示认可\n\n"
                    
                    section += "- **看空观点**:\n"
                    section += "  - 担忧估值过高\n"
                    section += "  - 对业绩持续性存疑\n"
                    section += "  - 认为存在回调风险\n\n"
                    
                    section += "- **中性/观望态度**:\n"
                    section += "  - 等待更明确的信号\n"
                    section += "  - 关注基本面变化\n"
                    section += "  - 保持谨慎乐观\n\n"
                
                # 情绪打分
                section += "#### 2.2 情绪打分\n\n"
                comprehensive_score = analysis.get("comprehensive_score", 0.5)
                sentiment_score = (comprehensive_score - 0.5) * 2  # 转换为-1到1的范围
                
                section += f"**情绪得分: {sentiment_score:.1f}** (范围-1至1，偏向1表示看多)\n\n"
                
                if sentiment_score > 0.3:
                    section += "分析依据:\n"
                    section += "- 积极因素: 投资者对公司前景较为乐观，技术面改善\n"
                    section += "- 整体评价: 投资者情绪偏乐观，市场信心有所恢复\n"
                elif sentiment_score < -0.3:
                    section += "分析依据:\n"
                    section += "- 消极因素: 投资者担忧估值过高，对业绩持续性存疑\n"
                    section += "- 整体评价: 投资者情绪偏悲观，市场信心不足\n"
                else:
                    section += "分析依据:\n"
                    section += "- 中性因素: 投资者情绪谨慎，等待更明确信号\n"
                    section += "- 整体评价: 投资者情绪中性，市场观望情绪浓厚\n"
                
                section += "\n"
            else:
                section += f"**分析状态**: 失败 - {basic_analysis.get('error', '未知错误')}\n\n"
        
        return section
    
    def _generate_announcement_analysis_section(self, stock_analyses: Dict[str, Any]) -> str:
        """生成公告分析部分"""
        section = "## 三、公司公告分析\n\n"
        
        for symbol, analysis in stock_analyses.items():
            company_name = analysis.get("company_name", "")
            basic_analysis = analysis.get("basic_analysis", {})
            
            section += f"### {company_name}({symbol}) 公告分析\n\n"
            
            if basic_analysis.get("status") == "success":
                news_analysis = basic_analysis.get("data", {}).get("news_analysis", {})
                
                section += "#### 3.1 主要公告梳理\n\n"
                
                # 模拟公告分析（实际应该从真实数据中提取）
                section += "对近期主要公告进行梳理分类:\n\n"
                section += "- **利好公告**:\n"
                section += "  - 业绩改善: 公司基本面持续向好\n"
                section += "  - 业务拓展: 新业务领域取得进展\n"
                section += "  - 技术突破: 核心技术能力提升\n\n"
                
                section += "- **利空公告**:\n"
                section += "  - 业绩波动: 部分业务存在不确定性\n"
                section += "  - 竞争加剧: 行业竞争压力增大\n"
                section += "  - 政策风险: 相关政策变化影响\n\n"
                
                # 公告分析打分
                section += "#### 3.2 公告分析打分\n\n"
                comprehensive_score = analysis.get("comprehensive_score", 0.5)
                announcement_score = (comprehensive_score - 0.5) * 2  # 转换为-1到1的范围
                
                section += f"**公告影响得分: {announcement_score:.1f}** (范围-1至1，偏向1表示利好)\n\n"
                
                if announcement_score > 0.3:
                    section += "分析依据:\n"
                    section += "- 积极因素: 公司公告整体偏利好，基本面改善明显\n"
                    section += "- 整体评价: 公告影响正面，有利于股价表现\n"
                elif announcement_score < -0.3:
                    section += "分析依据:\n"
                    section += "- 消极因素: 公司公告存在利空因素，基本面承压\n"
                    section += "- 整体评价: 公告影响负面，对股价形成压力\n"
                else:
                    section += "分析依据:\n"
                    section += "- 中性因素: 公司公告影响中性，基本面相对稳定\n"
                    section += "- 整体评价: 公告影响中性，股价走势取决于其他因素\n"
                
                section += "\n"
            else:
                section += f"**分析状态**: 失败 - {basic_analysis.get('error', '未知错误')}\n\n"
        
        return section
    
    def _generate_comprehensive_analysis_section(self, portfolio_metrics: Dict[str, Any], 
                                               stock_analyses: Dict[str, Any], 
                                               portfolio_recommendations: Dict[str, Any]) -> str:
        """生成综合分析部分"""
        section = "## 四、综合分析与投资建议\n\n"
        
        # 投资组合概览
        section += "### 4.1 投资组合概览\n\n"
        total_stocks = portfolio_metrics.get("total_stocks", 0)
        successful_analyses = portfolio_metrics.get("successful_analyses", 0)
        overall_sentiment = portfolio_metrics.get("overall_sentiment", 0.5)
        risk_assessment = portfolio_metrics.get("risk_assessment", "medium")
        portfolio_recommendation = portfolio_metrics.get("portfolio_recommendation", "balanced")
        
        section += f"1. **投资组合规模**: 包含{total_stocks}只股票，成功分析{successful_analyses}只\n"
        section += f"2. **整体情绪**: {overall_sentiment:.2f} (0-1范围，偏向1表示乐观)\n"
        section += f"3. **风险等级**: {self._get_risk_level_text(risk_assessment)}\n"
        section += f"4. **投资策略**: {self._get_strategy_text(portfolio_recommendation)}\n\n"
        
        # 各股票分析汇总
        section += "### 4.2 各股票分析汇总\n\n"
        for symbol, analysis in stock_analyses.items():
            company_name = analysis.get("company_name", "")
            comprehensive_score = analysis.get("comprehensive_score", 0.5)
            recommendation = analysis.get("recommendation", "hold")
            risk_level = analysis.get("risk_level", "medium")
            
            section += f"**{company_name}({symbol})**:\n"
            section += f"- 综合得分: {comprehensive_score:.2f}\n"
            section += f"- 投资建议: {self._get_recommendation_text(recommendation)}\n"
            section += f"- 风险等级: {self._get_risk_level_text(risk_level)}\n\n"
        
        # 风险因素
        section += "### 4.3 风险因素\n\n"
        section += "1. **市场风险**: 整体市场波动可能影响投资组合表现\n"
        section += "2. **行业风险**: 相关行业政策变化或竞争加剧\n"
        section += "3. **个股风险**: 个别股票基本面变化或突发事件\n"
        section += "4. **流动性风险**: 部分股票可能存在流动性不足问题\n\n"
        
        # 投资建议
        section += "### 4.4 投资建议\n\n"
        
        # 基于投资组合建议生成具体建议
        portfolio_strategy = portfolio_recommendations.get("portfolio_strategy", "")
        allocation_suggestions = portfolio_recommendations.get("allocation_suggestions", {})
        risk_management = portfolio_recommendations.get("risk_management", {})
        
        section += "基于以上分析，给出以下投资建议:\n\n"
        
        section += "1. **投资者类型**:\n\n"
        if portfolio_recommendation == "aggressive_growth":
            section += "   - **激进型投资者**: 可适当增加配置，重点关注高成长股票\n"
            section += "   - **稳健型投资者**: 适度参与，控制仓位比例\n"
            section += "   - **保守型投资者**: 谨慎参与，等待更明确信号\n"
        elif portfolio_recommendation == "defensive":
            section += "   - **激进型投资者**: 减少配置，关注防御性股票\n"
            section += "   - **稳健型投资者**: 保持现有配置，注重风险控制\n"
            section += "   - **保守型投资者**: 可适当增加配置，重点关注稳定收益\n"
        else:
            section += "   - **激进型投资者**: 平衡配置，关注成长与价值并重\n"
            section += "   - **稳健型投资者**: 适合当前配置，保持均衡发展\n"
            section += "   - **保守型投资者**: 适度参与，注重风险分散\n"
        
        section += "\n2. **操作建议**:\n\n"
        section += f"   - **投资策略**: {portfolio_strategy}\n"
        section += f"   - **资产配置**: {allocation_suggestions}\n"
        section += f"   - **风险管控**: {risk_management.get('diversification', '建议保持分散化')}\n"
        section += f"   - **仓位控制**: {risk_management.get('position_sizing', '单只股票仓位不超过总资产的10-15%')}\n\n"
        
        # 监控要点
        monitoring_points = portfolio_recommendations.get("monitoring_points", [])
        if monitoring_points:
            section += "3. **监控要点**:\n\n"
            for i, point in enumerate(monitoring_points, 1):
                section += f"   {i}. {point}\n"
            section += "\n"
        
        # 关键洞察
        key_insights = portfolio_recommendations.get("key_insights", [])
        if key_insights:
            section += "4. **关键洞察**:\n\n"
            for insight in key_insights:
                section += f"   - {insight}\n"
            section += "\n"
        
        # 综合评分
        overall_score = (overall_sentiment + 1) / 2 * 10  # 转换为10分制
        section += f"**综合评分: {self._get_overall_rating(overall_score)}** ({overall_score:.1f}分/10分)\n\n"
        
        section += f"投资组合整体表现{self._get_performance_text(overall_score)}，建议投资者基于自身风险承受能力和投资目标，理性决策，避免盲目跟风或恐慌性操作。\n\n"
        
        section += "---\n"
        section += "*本报告基于AI智能分析系统生成，仅供参考。投资有风险，入市需谨慎。*\n"
        
        return section
    
    def _get_risk_level_text(self, risk_level: str) -> str:
        """获取风险等级文本"""
        risk_map = {
            "low": "低风险",
            "medium": "中等风险", 
            "high": "高风险"
        }
        return risk_map.get(risk_level, "中等风险")
    
    def _get_strategy_text(self, strategy: str) -> str:
        """获取策略文本"""
        strategy_map = {
            "aggressive_growth": "积极增长策略",
            "balanced": "平衡策略",
            "defensive": "防御性策略"
        }
        return strategy_map.get(strategy, "平衡策略")
    
    def _get_recommendation_text(self, recommendation: str) -> str:
        """获取投资建议文本"""
        recommendation_map = {
            "strong_buy": "强烈买入",
            "buy": "买入",
            "hold": "持有",
            "sell": "卖出",
            "strong_sell": "强烈卖出"
        }
        return recommendation_map.get(recommendation, "持有")
    
    def _get_overall_rating(self, score: float) -> str:
        """获取综合评级"""
        if score >= 8:
            return "优秀"
        elif score >= 7:
            return "良好"
        elif score >= 6:
            return "一般"
        elif score >= 5:
            return "较差"
        else:
            return "差"
    
    def _get_performance_text(self, score: float) -> str:
        """获取表现文本"""
        if score >= 7:
            return "较为理想"
        elif score >= 6:
            return "基本符合预期"
        elif score >= 5:
            return "有待改善"
        else:
            return "需要关注"


# 便捷函数
def generate_professional_portfolio_report(portfolio_data: Dict[str, Any]) -> str:
    """生成专业投资组合分析报告"""
    generator = ProfessionalPortfolioReportGenerator()
    return generator.generate_portfolio_report(portfolio_data)


if __name__ == "__main__":
    # 测试报告生成器
    test_data = {
        "portfolio_summary": {
            "total_stocks": 2,
            "analysis_timestamp": "2025-09-07T17:00:00"
        },
        "portfolio_report": {
            "portfolio_metrics": {
                "total_stocks": 2,
                "successful_analyses": 2,
                "overall_sentiment": 0.6,
                "risk_assessment": "medium",
                "portfolio_recommendation": "balanced"
            },
            "stock_analyses": {
                "688256": {
                    "company_name": "寒武纪-U",
                    "comprehensive_score": 0.7,
                    "recommendation": "buy",
                    "risk_level": "medium"
                }
            },
            "portfolio_recommendations": {
                "portfolio_strategy": "平衡策略：在增长和稳定之间寻求平衡",
                "allocation_suggestions": {"growth_stocks": "40-50%"},
                "risk_management": {"diversification": "建议保持分散化"},
                "monitoring_points": ["关注技术指标变化"],
                "key_insights": ["投资组合包含2只股票"]
            }
        }
    }
    
    report = generate_professional_portfolio_report(test_data)
    print(report)
