"""
真实投资建议生成器 - 基于真实分析数据生成个性化投资建议
"""

import logging
from typing import Dict, Any, List
from datetime import datetime

logger = logging.getLogger(__name__)


class RealInvestmentRecommendationGenerator:
    """真实投资建议生成器"""
    
    def __init__(self):
        self.name = "real_investment_recommendation_generator"
        self.description = "基于真实分析数据生成个性化投资建议"
    
    def generate_comprehensive_recommendations(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """生成综合投资建议"""
        try:
            # 提取分析数据
            market_data = analysis_data.get("market_data", {})
            news_data = analysis_data.get("news", {})
            comment_data = analysis_data.get("comment", {})
            technical_data = analysis_data.get("technical", {})
            
            # 为每只股票生成个性化建议
            stock_recommendations = {}
            for symbol in market_data.get("data", {}).keys():
                stock_analysis = {
                    "market": market_data.get("data", {}).get(symbol, {}),
                    "news": news_data.get("data", {}).get(symbol, {}),
                    "comment": comment_data.get("data", {}).get(symbol, {}),
                    "technical": technical_data.get("data", {}).get(symbol, {})
                }
                
                recommendation = self._generate_stock_recommendation(symbol, stock_analysis)
                stock_recommendations[symbol] = recommendation
            
            # 生成投资组合整体建议
            portfolio_recommendation = self._generate_portfolio_recommendation(stock_recommendations)
            
            return {
                "stock_recommendations": stock_recommendations,
                "portfolio_recommendation": portfolio_recommendation,
                "generated_at": datetime.now().isoformat(),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Failed to generate investment recommendations: {e}")
            return {
                "stock_recommendations": {},
                "portfolio_recommendation": self._get_fallback_recommendation(),
                "generated_at": datetime.now().isoformat(),
                "status": "failed",
                "error": str(e)
            }
    
    def _generate_stock_recommendation(self, symbol: str, stock_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """为单只股票生成个性化投资建议"""
        try:
            market = stock_analysis.get("market", {})
            news = stock_analysis.get("news", {})
            comment = stock_analysis.get("comment", {})
            technical = stock_analysis.get("technical", {})
            
            # 提取关键指标
            current_price = market.get("current_price", 0)
            price_change = float(market.get("price_change", "0%").replace("%", ""))
            pe_ratio = market.get("pe_ratio", 0)
            pb_ratio = market.get("pb_ratio", 0)
            volume = market.get("volume", 0)
            
            # 新闻和评论情绪
            news_sentiment = news.get("sentiment_score", 0.5)
            comment_sentiment = comment.get("sentiment_score", 0.5)
            
            # 技术指标
            rsi = technical.get("rsi", 50)
            trend = technical.get("trend", "未知")
            recommendation = technical.get("recommendation", "观望")
            
            # 综合评分计算
            overall_score = self._calculate_overall_score(
                price_change, pe_ratio, pb_ratio, news_sentiment, 
                comment_sentiment, rsi, volume
            )
            
            # 生成投资建议
            investment_action = self._determine_investment_action(overall_score, price_change, rsi, pe_ratio)
            
            # 生成风险提示
            risk_warnings = self._generate_risk_warnings(pe_ratio, pb_ratio, price_change, volume)
            
            # 生成操作建议
            operation_suggestions = self._generate_operation_suggestions(
                investment_action, current_price, technical.get("support", 0), 
                technical.get("resistance", 0), trend
            )
            
            return {
                "symbol": symbol,
                "overall_score": overall_score,
                "investment_action": investment_action,
                "risk_warnings": risk_warnings,
                "operation_suggestions": operation_suggestions,
                "key_factors": {
                    "price_change": price_change,
                    "pe_ratio": pe_ratio,
                    "pb_ratio": pb_ratio,
                    "news_sentiment": news_sentiment,
                    "comment_sentiment": comment_sentiment,
                    "rsi": rsi,
                    "trend": trend
                },
                "confidence_level": self._calculate_confidence_level(overall_score, volume),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Failed to generate recommendation for {symbol}: {e}")
            return {
                "symbol": symbol,
                "overall_score": 0.5,
                "investment_action": "观望",
                "risk_warnings": ["数据不足，建议谨慎操作"],
                "operation_suggestions": ["等待更多数据"],
                "key_factors": {},
                "confidence_level": "低",
                "status": "failed",
                "error": str(e)
            }
    
    def _calculate_overall_score(self, price_change: float, pe_ratio: float, pb_ratio: float,
                                news_sentiment: float, comment_sentiment: float, rsi: float, volume: int) -> float:
        """计算综合评分"""
        try:
            # 价格变化评分 (0-1)
            price_score = min(1, max(0, (price_change + 10) / 20))  # -10%到+10%映射到0-1
            
            # 估值评分 (0-1)
            valuation_score = 1.0
            if pe_ratio > 0:
                if pe_ratio < 15:
                    valuation_score = 0.8  # 低估值
                elif pe_ratio < 25:
                    valuation_score = 0.6  # 合理估值
                elif pe_ratio < 40:
                    valuation_score = 0.4  # 高估值
                else:
                    valuation_score = 0.2  # 过高估值
            
            # 情绪评分 (0-1)
            sentiment_score = (news_sentiment + comment_sentiment) / 2
            
            # 技术评分 (0-1)
            if rsi < 30:
                technical_score = 0.8  # 超卖
            elif rsi < 50:
                technical_score = 0.6  # 偏弱
            elif rsi < 70:
                technical_score = 0.4  # 偏强
            else:
                technical_score = 0.2  # 超买
            
            # 成交量评分 (0-1)
            volume_score = min(1, volume / 10000000)  # 1000万为满分
            
            # 加权综合评分
            overall_score = (
                price_score * 0.25 +
                valuation_score * 0.25 +
                sentiment_score * 0.2 +
                technical_score * 0.2 +
                volume_score * 0.1
            )
            
            return round(overall_score, 2)
            
        except Exception as e:
            logger.error(f"Failed to calculate overall score: {e}")
            return 0.5
    
    def _determine_investment_action(self, overall_score: float, price_change: float, rsi: float, pe_ratio: float) -> str:
        """确定投资行动"""
        try:
            if overall_score >= 0.7:
                if price_change > 5 and rsi > 70:
                    return "减仓"
                elif pe_ratio > 30:
                    return "谨慎买入"
                else:
                    return "买入"
            elif overall_score >= 0.5:
                if price_change < -5 and rsi < 30:
                    return "逢低买入"
                elif price_change > 3:
                    return "持有"
                else:
                    return "观望"
            elif overall_score >= 0.3:
                if price_change < -10:
                    return "逢低买入"
                else:
                    return "减仓"
            else:
                return "卖出"
                
        except Exception as e:
            logger.error(f"Failed to determine investment action: {e}")
            return "观望"
    
    def _generate_risk_warnings(self, pe_ratio: float, pb_ratio: float, price_change: float, volume: int) -> List[str]:
        """生成风险提示"""
        warnings = []
        
        try:
            # 估值风险
            if pe_ratio > 40:
                warnings.append("市盈率过高，存在估值风险")
            elif pe_ratio > 25:
                warnings.append("市盈率偏高，需关注估值合理性")
            
            if pb_ratio > 5:
                warnings.append("市净率过高，资产质量需关注")
            elif pb_ratio > 3:
                warnings.append("市净率偏高，需关注资产质量")
            
            # 价格波动风险
            if abs(price_change) > 10:
                warnings.append("价格波动较大，注意短期风险")
            elif abs(price_change) > 5:
                warnings.append("价格波动较大，建议控制仓位")
            
            # 流动性风险
            if volume < 1000000:
                warnings.append("成交量较低，存在流动性风险")
            elif volume < 5000000:
                warnings.append("成交量偏低，注意流动性")
            
            # 通用风险提示
            if not warnings:
                warnings.append("投资有风险，入市需谨慎")
            
            return warnings
            
        except Exception as e:
            logger.error(f"Failed to generate risk warnings: {e}")
            return ["投资有风险，入市需谨慎"]
    
    def _generate_operation_suggestions(self, investment_action: str, current_price: float, 
                                      support: float, resistance: float, trend: str) -> List[str]:
        """生成操作建议"""
        suggestions = []
        
        try:
            # 基于投资行动的建议
            if investment_action == "买入":
                suggestions.append("建议分批建仓，控制单次买入比例")
                if support > 0:
                    suggestions.append(f"设置止损位：{support:.2f}")
                if resistance > 0:
                    suggestions.append(f"目标价位：{resistance:.2f}")
            elif investment_action == "减仓":
                suggestions.append("建议分批减仓，避免集中抛售")
                suggestions.append("保留核心仓位，等待更好时机")
            elif investment_action == "卖出":
                suggestions.append("建议及时止损，控制风险")
                suggestions.append("等待技术面改善后再考虑重新入场")
            elif investment_action == "逢低买入":
                suggestions.append("等待回调机会，分批建仓")
                if support > 0:
                    suggestions.append(f"关注支撑位：{support:.2f}")
            else:  # 观望
                suggestions.append("保持观望，等待明确信号")
                suggestions.append("关注技术指标变化")
            
            # 基于趋势的建议
            if trend in ["强势上涨", "温和上涨"]:
                suggestions.append("趋势向上，可适当增加仓位")
            elif trend in ["大幅下跌", "温和下跌"]:
                suggestions.append("趋势向下，注意风险控制")
            elif trend == "横盘整理":
                suggestions.append("横盘整理，等待突破方向")
            
            # 通用建议
            suggestions.append("定期关注基本面变化")
            suggestions.append("设置合理的止盈止损位")
            
            return suggestions
            
        except Exception as e:
            logger.error(f"Failed to generate operation suggestions: {e}")
            return ["关注技术指标变化", "设置合理的止盈止损位"]
    
    def _calculate_confidence_level(self, overall_score: float, volume: int) -> str:
        """计算置信度"""
        try:
            if overall_score >= 0.7 and volume > 10000000:
                return "高"
            elif overall_score >= 0.5 and volume > 5000000:
                return "中"
            else:
                return "低"
        except Exception as e:
            logger.error(f"Failed to calculate confidence level: {e}")
            return "低"
    
    def _generate_portfolio_recommendation(self, stock_recommendations: Dict[str, Any]) -> Dict[str, Any]:
        """生成投资组合整体建议"""
        try:
            if not stock_recommendations:
                return self._get_fallback_recommendation()
            
            # 统计投资行动
            actions = [rec.get("investment_action", "观望") for rec in stock_recommendations.values()]
            buy_count = actions.count("买入") + actions.count("逢低买入")
            hold_count = actions.count("持有") + actions.count("观望")
            sell_count = actions.count("卖出") + actions.count("减仓")
            
            # 计算平均评分
            scores = [rec.get("overall_score", 0.5) for rec in stock_recommendations.values()]
            avg_score = sum(scores) / len(scores) if scores else 0.5
            
            # 生成组合建议
            if buy_count > sell_count:
                portfolio_action = "积极配置"
            elif sell_count > buy_count:
                portfolio_action = "谨慎减仓"
            else:
                portfolio_action = "均衡配置"
            
            return {
                "portfolio_action": portfolio_action,
                "average_score": round(avg_score, 2),
                "buy_count": buy_count,
                "hold_count": hold_count,
                "sell_count": sell_count,
                "total_stocks": len(stock_recommendations),
                "recommendation_summary": f"投资组合包含{len(stock_recommendations)}只股票，平均评分{avg_score:.2f}，建议{portfolio_action}",
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Failed to generate portfolio recommendation: {e}")
            return self._get_fallback_recommendation()
    
    def _get_fallback_recommendation(self) -> Dict[str, Any]:
        """获取备用建议"""
        return {
            "portfolio_action": "观望",
            "average_score": 0.5,
            "buy_count": 0,
            "hold_count": 0,
            "sell_count": 0,
            "total_stocks": 0,
            "recommendation_summary": "数据不足，建议保持观望",
            "status": "failed"
        }


# 全局实例
real_investment_recommendation_generator = RealInvestmentRecommendationGenerator()


# 便捷函数
def generate_real_investment_recommendations(analysis_data: Dict[str, Any]) -> Dict[str, Any]:
    """生成真实投资建议的便捷函数"""
    return real_investment_recommendation_generator.generate_comprehensive_recommendations(analysis_data)
