"""
综合投资分析系统
整合技术面、基本面、情绪面、新闻面分析
提供专业的投资建议和风险评估
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta
from .mcp_stock_tools import MCPStockTools
from .professional_analysis import ProfessionalStockAnalyzer


class ComprehensiveInvestmentAnalyzer:
    """综合投资分析器"""
    
    def __init__(self):
        self.mcp_tools = MCPStockTools()
        self.professional_analyzer = ProfessionalStockAnalyzer()
    
    def analyze_investment_opportunity(self, symbol: str, company_name: str = "", 
                                     analysis_type: str = "comprehensive") -> Dict[str, Any]:
        """综合分析投资机会"""
        
        # 获取基础数据
        market = self.professional_analyzer.identify_market(symbol)
        
        # 获取历史数据
        hist_data = self.mcp_tools.get_stock_hist(symbol, "daily", 
                                                 self._get_start_date(), 
                                                 self._get_end_date())
        
        # 获取评论数据
        comments_data = self.mcp_tools.get_stock_comments(symbol)
        
        # 获取公告数据
        notices_data = self.mcp_tools.get_stock_notices(symbol)
        
        # 进行专业分析
        professional_analysis = self.professional_analyzer.analyze_stock(symbol, company_name)
        
        # 整合分析结果
        comprehensive_analysis = {
            "basic_info": {
                "symbol": symbol,
                "company_name": company_name or f"{symbol}公司",
                "market": market,
                "analysis_time": datetime.now().isoformat(),
                "analysis_type": analysis_type
            },
            "data_sources": {
                "historical_data": hist_data,
                "comments_data": comments_data,
                "notices_data": notices_data
            },
            "analysis_results": {
                "technical_analysis": self._enhance_technical_analysis(
                    professional_analysis["analysis_structure"]["technical_analysis"],
                    hist_data
                ),
                "fundamental_analysis": self._enhance_fundamental_analysis(
                    professional_analysis["analysis_structure"]["fundamental_analysis"],
                    notices_data
                ),
                "sentiment_analysis": self._enhance_sentiment_analysis(
                    professional_analysis["analysis_structure"]["sentiment_analysis"],
                    comments_data
                ),
                "news_analysis": self._enhance_news_analysis(
                    professional_analysis["analysis_structure"]["news_analysis"],
                    notices_data
                )
            },
            "investment_recommendation": {}
        }
        
        # 生成最终投资建议
        comprehensive_analysis["investment_recommendation"] = self._generate_final_recommendation(
            comprehensive_analysis["analysis_results"]
        )
        
        return comprehensive_analysis
    
    def _enhance_technical_analysis(self, base_analysis: Dict[str, Any], 
                                  hist_data: Dict[str, Any]) -> Dict[str, Any]:
        """增强技术面分析"""
        if "error" in hist_data:
            return base_analysis
        
        # 基于历史数据增强分析
        data = hist_data.get("data", [])
        if data:
            recent_prices = [d["close"] for d in data[:5]]
            recent_volumes = [d["volume"] for d in data[:5]]
            
            # 计算技术指标
            price_trend = self._calculate_price_trend(recent_prices)
            volume_trend = self._calculate_volume_trend(recent_volumes)
            
            base_analysis["enhanced_indicators"] = {
                "price_trend": price_trend,
                "volume_trend": volume_trend,
                "recent_volatility": self._calculate_volatility(recent_prices),
                "support_resistance": self._identify_support_resistance(data)
            }
            
            # 更新技术面得分
            base_analysis["technical_score"] = self._calculate_technical_score(
                price_trend, volume_trend, data
            )
        
        return base_analysis
    
    def _enhance_fundamental_analysis(self, base_analysis: Dict[str, Any], 
                                    notices_data: Dict[str, Any]) -> Dict[str, Any]:
        """增强基本面分析"""
        if "error" in notices_data:
            return base_analysis
        
        # 基于公告数据增强分析
        notices = notices_data.get("notices", [])
        impact_score = notices_data.get("impact_analysis", {}).get("impact_score", 0)
        
        base_analysis["enhanced_metrics"] = {
            "recent_announcements": len(notices),
            "positive_announcements": sum(1 for n in notices if n.get("impact") == "positive"),
            "negative_announcements": sum(1 for n in notices if n.get("impact") == "negative"),
            "announcement_impact": impact_score
        }
        
        # 更新基本面得分
        base_analysis["fundamental_score"] = self._calculate_fundamental_score(
            base_analysis["fundamental_score"], impact_score
        )
        
        return base_analysis
    
    def _enhance_sentiment_analysis(self, base_analysis: Dict[str, Any], 
                                  comments_data: Dict[str, Any]) -> Dict[str, Any]:
        """增强情绪面分析"""
        if "error" in comments_data:
            return base_analysis
        
        # 基于评论数据增强分析
        sentiment_analysis = comments_data.get("sentiment_analysis", {})
        comments = comments_data.get("comments", [])
        
        base_analysis["enhanced_sentiment"] = {
            "total_comments": sentiment_analysis.get("total_comments", 0),
            "sentiment_distribution": {
                "positive": sentiment_analysis.get("positive_comments", 0),
                "negative": sentiment_analysis.get("negative_comments", 0),
                "neutral": sentiment_analysis.get("neutral_comments", 0)
            },
            "sentiment_trend": self._analyze_sentiment_trend(comments),
            "key_sentiment_themes": self._extract_sentiment_themes(comments)
        }
        
        # 更新情绪面得分
        base_analysis["sentiment_score"] = sentiment_analysis.get("sentiment_score", 0)
        
        return base_analysis
    
    def _enhance_news_analysis(self, base_analysis: Dict[str, Any], 
                             notices_data: Dict[str, Any]) -> Dict[str, Any]:
        """增强新闻面分析"""
        if "error" in notices_data:
            return base_analysis
        
        # 基于公告数据增强分析
        notices = notices_data.get("notices", [])
        impact_analysis = notices_data.get("impact_analysis", {})
        
        base_analysis["enhanced_news"] = {
            "recent_announcements": notices,
            "news_impact_score": impact_analysis.get("impact_score", 0),
            "news_categories": self._categorize_news(notices),
            "news_timeline": self._create_news_timeline(notices)
        }
        
        # 更新新闻面得分
        base_analysis["news_score"] = impact_analysis.get("impact_score", 0)
        
        return base_analysis
    
    def _generate_final_recommendation(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """生成最终投资建议"""
        # 获取各维度得分
        technical_score = analysis_results["technical_analysis"]["technical_score"]
        fundamental_score = analysis_results["fundamental_analysis"]["fundamental_score"]
        sentiment_score = analysis_results["sentiment_analysis"]["sentiment_score"]
        news_score = analysis_results["news_analysis"]["news_score"]
        
        # 计算综合得分
        weights = {"technical": 0.3, "fundamental": 0.4, "sentiment": 0.2, "news": 0.1}
        overall_score = (
            technical_score * weights["technical"] +
            fundamental_score * weights["fundamental"] +
            sentiment_score * weights["sentiment"] +
            news_score * weights["news"]
        )
        
        # 生成投资建议
        recommendation = self._generate_recommendation_level(overall_score)
        risk_assessment = self._assess_risk_level(analysis_results)
        investment_thesis = self._generate_investment_thesis(analysis_results, overall_score)
        
        return {
            "overall_score": round(overall_score, 2),
            "recommendation_level": recommendation["level"],
            "recommendation_text": recommendation["text"],
            "risk_level": risk_assessment["level"],
            "risk_factors": risk_assessment["factors"],
            "investment_thesis": investment_thesis,
            "target_price": self._calculate_target_price(overall_score),
            "stop_loss": self._calculate_stop_loss(overall_score),
            "position_sizing": self._recommend_position_sizing(overall_score, risk_assessment["level"]),
            "time_horizon": self._recommend_time_horizon(overall_score),
            "key_catalysts": self._identify_key_catalysts(analysis_results),
            "monitoring_points": self._identify_monitoring_points(analysis_results)
        }
    
    def _calculate_price_trend(self, prices: List[float]) -> str:
        """计算价格趋势"""
        if len(prices) < 2:
            return "数据不足"
        
        recent_change = (prices[0] - prices[-1]) / prices[-1]
        if recent_change > 0.05:
            return "强势上涨"
        elif recent_change > 0.02:
            return "温和上涨"
        elif recent_change > -0.02:
            return "横盘整理"
        elif recent_change > -0.05:
            return "温和下跌"
        else:
            return "明显下跌"
    
    def _calculate_volume_trend(self, volumes: List[int]) -> str:
        """计算成交量趋势"""
        if len(volumes) < 2:
            return "数据不足"
        
        recent_avg = sum(volumes[:3]) / 3
        historical_avg = sum(volumes[3:]) / len(volumes[3:]) if len(volumes) > 3 else recent_avg
        
        if recent_avg > historical_avg * 1.5:
            return "放量"
        elif recent_avg > historical_avg * 1.2:
            return "温和放量"
        elif recent_avg < historical_avg * 0.8:
            return "缩量"
        else:
            return "正常"
    
    def _calculate_volatility(self, prices: List[float]) -> float:
        """计算波动率"""
        if len(prices) < 2:
            return 0.0
        
        returns = [(prices[i] - prices[i+1]) / prices[i+1] for i in range(len(prices)-1)]
        mean_return = sum(returns) / len(returns)
        variance = sum((r - mean_return) ** 2 for r in returns) / len(returns)
        return variance ** 0.5
    
    def _identify_support_resistance(self, data: List[Dict[str, Any]]) -> Dict[str, List[float]]:
        """识别支撑位和阻力位"""
        if not data:
            return {"support": [], "resistance": []}
        
        prices = [d["close"] for d in data]
        highs = [d["high"] for d in data]
        lows = [d["low"] for d in data]
        
        # 简化的支撑阻力位识别
        support_levels = sorted(set(lows))[:3]
        resistance_levels = sorted(set(highs), reverse=True)[:3]
        
        return {
            "support": support_levels,
            "resistance": resistance_levels
        }
    
    def _calculate_technical_score(self, price_trend: str, volume_trend: str, 
                                 data: List[Dict[str, Any]]) -> float:
        """计算技术面得分"""
        score = 0.0
        
        # 价格趋势得分
        trend_scores = {
            "强势上涨": 0.8,
            "温和上涨": 0.4,
            "横盘整理": 0.0,
            "温和下跌": -0.4,
            "明显下跌": -0.8
        }
        score += trend_scores.get(price_trend, 0.0) * 0.6
        
        # 成交量得分
        volume_scores = {
            "放量": 0.3,
            "温和放量": 0.1,
            "正常": 0.0,
            "缩量": -0.2
        }
        score += volume_scores.get(volume_trend, 0.0) * 0.4
        
        return max(-1.0, min(1.0, score))
    
    def _calculate_fundamental_score(self, base_score: float, impact_score: float) -> float:
        """计算基本面得分"""
        return max(-1.0, min(1.0, base_score + impact_score * 0.3))
    
    def _analyze_sentiment_trend(self, comments: List[Dict[str, Any]]) -> str:
        """分析情绪趋势"""
        if not comments:
            return "无数据"
        
        recent_sentiment = sum(1 for c in comments[:3] if c.get("sentiment") == "positive")
        if recent_sentiment >= 2:
            return "情绪转暖"
        elif recent_sentiment == 1:
            return "情绪中性"
        else:
            return "情绪偏冷"
    
    def _extract_sentiment_themes(self, comments: List[Dict[str, Any]]) -> List[str]:
        """提取情绪主题"""
        themes = []
        for comment in comments:
            content = comment.get("content", "")
            if "技术" in content or "创新" in content:
                themes.append("技术实力")
            elif "估值" in content or "价格" in content:
                themes.append("估值水平")
            elif "业绩" in content or "盈利" in content:
                themes.append("业绩表现")
            elif "市场" in content or "行业" in content:
                themes.append("市场环境")
        
        return list(set(themes))
    
    def _categorize_news(self, notices: List[Dict[str, Any]]) -> Dict[str, int]:
        """新闻分类"""
        categories = {}
        for notice in notices:
            notice_type = notice.get("type", "其他")
            categories[notice_type] = categories.get(notice_type, 0) + 1
        return categories
    
    def _create_news_timeline(self, notices: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """创建新闻时间线"""
        return sorted(notices, key=lambda x: x.get("date", ""), reverse=True)
    
    def _generate_recommendation_level(self, score: float) -> Dict[str, str]:
        """生成建议等级"""
        if score >= 0.6:
            return {"level": "强烈买入", "text": "综合评分优秀，强烈建议买入"}
        elif score >= 0.3:
            return {"level": "买入", "text": "综合评分良好，建议买入"}
        elif score >= 0.0:
            return {"level": "持有", "text": "综合评分中性，建议持有"}
        elif score >= -0.3:
            return {"level": "卖出", "text": "综合评分偏弱，建议卖出"}
        else:
            return {"level": "强烈卖出", "text": "综合评分较差，强烈建议卖出"}
    
    def _assess_risk_level(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """评估风险等级"""
        technical_score = analysis_results["technical_analysis"]["technical_score"]
        fundamental_score = analysis_results["fundamental_analysis"]["fundamental_score"]
        sentiment_score = analysis_results["sentiment_analysis"]["sentiment_score"]
        
        # 计算风险因子
        risk_factors = []
        if technical_score < -0.3:
            risk_factors.append("技术面偏弱")
        if fundamental_score < -0.3:
            risk_factors.append("基本面存忧")
        if sentiment_score < -0.3:
            risk_factors.append("市场情绪悲观")
        
        # 确定风险等级
        if len(risk_factors) >= 2:
            risk_level = "高"
        elif len(risk_factors) == 1:
            risk_level = "中等"
        else:
            risk_level = "低"
        
        return {"level": risk_level, "factors": risk_factors}
    
    def _generate_investment_thesis(self, analysis_results: Dict[str, Any], 
                                  overall_score: float) -> str:
        """生成投资逻辑"""
        if overall_score >= 0.5:
            return """
            投资逻辑：该股票展现出强劲的投资价值，技术面、基本面、情绪面均表现良好。
            建议重点关注其核心竞争优势和未来增长潜力，适合中长期投资。
            """
        elif overall_score >= 0.2:
            return """
            投资逻辑：该股票具有较好的投资价值，但需要关注风险因素。
            建议适度配置，密切关注关键指标变化。
            """
        elif overall_score >= -0.2:
            return """
            投资逻辑：该股票投资价值中性，建议保持观望。
            等待更明确的投资信号或基本面改善。
            """
        else:
            return """
            投资逻辑：该股票存在较大风险，建议谨慎对待。
            除非有明确的催化剂，否则不建议重仓持有。
            """
    
    def _calculate_target_price(self, score: float) -> str:
        """计算目标价格"""
        if score >= 0.5:
            return "目标价格区间：当前价格的110-130%"
        elif score >= 0.2:
            return "目标价格区间：当前价格的105-120%"
        elif score >= -0.2:
            return "目标价格区间：当前价格的95-105%"
        else:
            return "目标价格区间：当前价格的80-95%"
    
    def _calculate_stop_loss(self, score: float) -> str:
        """计算止损位"""
        if score >= 0.3:
            return "止损位：当前价格的90-95%"
        elif score >= 0.0:
            return "止损位：当前价格的85-90%"
        else:
            return "止损位：当前价格的80-85%"
    
    def _recommend_position_sizing(self, score: float, risk_level: str) -> str:
        """推荐仓位大小"""
        if risk_level == "高":
            return "建议仓位：总资产的2-5%"
        elif risk_level == "中等":
            if score >= 0.3:
                return "建议仓位：总资产的5-10%"
            else:
                return "建议仓位：总资产的3-7%"
        else:
            if score >= 0.5:
                return "建议仓位：总资产的10-15%"
            else:
                return "建议仓位：总资产的7-12%"
    
    def _recommend_time_horizon(self, score: float) -> str:
        """推荐投资期限"""
        if score >= 0.5:
            return "投资期限：中长期（6-12个月）"
        elif score >= 0.2:
            return "投资期限：中短期（3-6个月）"
        else:
            return "投资期限：短期（1-3个月）"
    
    def _identify_key_catalysts(self, analysis_results: Dict[str, Any]) -> List[str]:
        """识别关键催化剂"""
        catalysts = []
        
        # 从公告中识别催化剂
        notices = analysis_results["news_analysis"].get("enhanced_news", {}).get("recent_announcements", [])
        for notice in notices:
            if notice.get("impact") == "positive":
                catalysts.append(f"正面催化剂：{notice.get('title', '')}")
        
        # 从情绪分析中识别催化剂
        sentiment_themes = analysis_results["sentiment_analysis"].get("enhanced_sentiment", {}).get("key_sentiment_themes", [])
        for theme in sentiment_themes:
            catalysts.append(f"市场关注：{theme}")
        
        return catalysts[:5]  # 返回前5个关键催化剂
    
    def _identify_monitoring_points(self, analysis_results: Dict[str, Any]) -> List[str]:
        """识别监控要点"""
        monitoring_points = []
        
        # 技术面监控要点
        technical_analysis = analysis_results["technical_analysis"]
        if "enhanced_indicators" in technical_analysis:
            monitoring_points.append("技术面：关注价格趋势和成交量变化")
        
        # 基本面监控要点
        fundamental_analysis = analysis_results["fundamental_analysis"]
        if "enhanced_metrics" in fundamental_analysis:
            monitoring_points.append("基本面：关注业绩公告和财务指标")
        
        # 情绪面监控要点
        sentiment_analysis = analysis_results["sentiment_analysis"]
        if "enhanced_sentiment" in sentiment_analysis:
            monitoring_points.append("情绪面：关注市场情绪变化和投资者评论")
        
        # 新闻面监控要点
        news_analysis = analysis_results["news_analysis"]
        if "enhanced_news" in news_analysis:
            monitoring_points.append("新闻面：关注公司公告和行业动态")
        
        return monitoring_points
    
    def _get_start_date(self) -> str:
        """获取开始日期（30天前）"""
        return (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    
    def _get_end_date(self) -> str:
        """获取结束日期（今天）"""
        return datetime.now().strftime("%Y-%m-%d")


def comprehensive_investment_analysis(symbol: str, company_name: str = "") -> str:
    """综合投资分析函数"""
    analyzer = ComprehensiveInvestmentAnalyzer()
    analysis = analyzer.analyze_investment_opportunity(symbol, company_name)
    
    # 格式化输出
    result = f"""
# {analysis['basic_info']['company_name']}({analysis['basic_info']['symbol']}) 综合投资分析报告

## 📊 基本信息
- **股票代码**: {analysis['basic_info']['symbol']}
- **公司名称**: {analysis['basic_info']['company_name']}
- **所属市场**: {analysis['basic_info']['market']}
- **分析时间**: {analysis['basic_info']['analysis_time']}

## 📈 技术面分析
- **技术面得分**: {analysis['analysis_results']['technical_analysis']['technical_score']:.2f}
- **价格趋势**: {analysis['analysis_results']['technical_analysis'].get('enhanced_indicators', {}).get('price_trend', 'N/A')}
- **成交量趋势**: {analysis['analysis_results']['technical_analysis'].get('enhanced_indicators', {}).get('volume_trend', 'N/A')}
- **波动率**: {analysis['analysis_results']['technical_analysis'].get('enhanced_indicators', {}).get('recent_volatility', 0):.3f}

## 💼 基本面分析
- **基本面得分**: {analysis['analysis_results']['fundamental_analysis']['fundamental_score']:.2f}
- **近期公告**: {analysis['analysis_results']['fundamental_analysis'].get('enhanced_metrics', {}).get('recent_announcements', 0)}条
- **正面公告**: {analysis['analysis_results']['fundamental_analysis'].get('enhanced_metrics', {}).get('positive_announcements', 0)}条
- **负面公告**: {analysis['analysis_results']['fundamental_analysis'].get('enhanced_metrics', {}).get('negative_announcements', 0)}条

## 😊 情绪面分析
- **情绪面得分**: {analysis['analysis_results']['sentiment_analysis']['sentiment_score']:.2f}
- **总评论数**: {analysis['analysis_results']['sentiment_analysis'].get('enhanced_sentiment', {}).get('total_comments', 0)}条
- **情绪趋势**: {analysis['analysis_results']['sentiment_analysis'].get('enhanced_sentiment', {}).get('sentiment_trend', 'N/A')}
- **关注主题**: {', '.join(analysis['analysis_results']['sentiment_analysis'].get('enhanced_sentiment', {}).get('key_sentiment_themes', []))}

## 📰 新闻面分析
- **新闻面得分**: {analysis['analysis_results']['news_analysis']['news_score']:.2f}
- **新闻影响**: {analysis['analysis_results']['news_analysis'].get('enhanced_news', {}).get('news_impact_score', 0):.2f}

## 🎯 投资建议
- **综合得分**: {analysis['investment_recommendation']['overall_score']:.2f}
- **建议等级**: {analysis['investment_recommendation']['recommendation_level']}
- **风险等级**: {analysis['investment_recommendation']['risk_level']}
- **建议仓位**: {analysis['investment_recommendation']['position_sizing']}
- **投资期限**: {analysis['investment_recommendation']['time_horizon']}

## 📋 投资逻辑
{analysis['investment_recommendation']['investment_thesis']}

## 🎯 目标价格与止损
- **目标价格**: {analysis['investment_recommendation']['target_price']}
- **止损位**: {analysis['investment_recommendation']['stop_loss']}

## 🚀 关键催化剂
{chr(10).join(['- ' + catalyst for catalyst in analysis['investment_recommendation']['key_catalysts']])}

## ⚠️ 风险因素
{chr(10).join(['- ' + risk for risk in analysis['investment_recommendation']['risk_factors']])}

## 📊 监控要点
{chr(10).join(['- ' + point for point in analysis['investment_recommendation']['monitoring_points']])}

---
*本分析基于历史数据和市场信息，仅供参考。投资有风险，入市需谨慎。*
"""
    
    return result


if __name__ == "__main__":
    # 测试综合投资分析
    print("=== 综合投资分析测试 ===")
    
    # 测试寒武纪分析
    result = comprehensive_investment_analysis("688256", "寒武纪-U")
    print(result)
