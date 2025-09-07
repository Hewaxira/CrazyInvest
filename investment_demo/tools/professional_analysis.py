"""
专业投资分析工具
提供结构化的股票分析，包括技术面、基本面、情绪面分析
支持A股、港股、美股等全球市场
"""

import re
import json
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import requests


class ProfessionalStockAnalyzer:
    """专业股票分析器"""
    
    def __init__(self):
        self.market_patterns = {
            'a_stock': {
                'patterns': [r'^6\d{5}$', r'^0\d{5}$', r'^002\d{3}$', r'^3\d{5}$', r'^688\d{3}$', r'^8\d{5}$'],
                'suffixes': ['.SH', '.SZ', '.BJ'],
                'name': 'A股'
            },
            'hk_stock': {
                'patterns': [r'^\d{4,5}$'],
                'suffixes': ['.HK'],
                'name': '港股'
            },
            'us_stock': {
                'patterns': [r'^[A-Z]{1,5}$'],
                'suffixes': ['.US', '.NYSE', '.NASDAQ'],
                'name': '美股'
            }
        }
    
    def identify_market(self, symbol: str) -> str:
        """识别股票所属市场"""
        clean_symbol = symbol.strip().upper()
        
        # 检查后缀
        for market, rules in self.market_patterns.items():
            for suffix in rules['suffixes']:
                if clean_symbol.endswith(suffix):
                    return market
        
        # 检查代码模式
        for market, rules in self.market_patterns.items():
            for pattern in rules['patterns']:
                if re.match(pattern, clean_symbol):
                    return market
        
        return 'us_stock'  # 默认为美股
    
    def analyze_stock(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """综合分析股票"""
        market = self.identify_market(symbol)
        
        analysis = {
            "symbol": symbol,
            "company_name": company_name or f"{symbol}公司",
            "market": market,
            "analysis_time": datetime.now().isoformat(),
            "analysis_structure": {
                "technical_analysis": self._technical_analysis(symbol, market),
                "fundamental_analysis": self._fundamental_analysis(symbol, market),
                "sentiment_analysis": self._sentiment_analysis(symbol, market),
                "news_analysis": self._news_analysis(symbol, market),
                "investment_recommendation": {}
            }
        }
        
        # 生成投资建议
        analysis["analysis_structure"]["investment_recommendation"] = self._generate_recommendation(
            analysis["analysis_structure"]
        )
        
        return analysis
    
    def _technical_analysis(self, symbol: str, market: str) -> Dict[str, Any]:
        """技术面分析"""
        return {
            "price_trend": {
                "current_price": "模拟价格",
                "price_change": "模拟涨跌",
                "price_change_percent": "模拟涨跌幅",
                "volume": "模拟成交量",
                "market_cap": "模拟市值"
            },
            "technical_indicators": {
                "ma5": "5日均线",
                "ma10": "10日均线", 
                "ma20": "20日均线",
                "rsi": "RSI指标",
                "macd": "MACD指标",
                "bollinger_bands": "布林带"
            },
            "trend_analysis": {
                "short_term": "短期趋势分析",
                "medium_term": "中期趋势分析",
                "long_term": "长期趋势分析"
            },
            "support_resistance": {
                "support_levels": ["支撑位1", "支撑位2"],
                "resistance_levels": ["阻力位1", "阻力位2"]
            },
            "technical_score": 0.3  # -1到1，偏向1表示技术面看好
        }
    
    def _fundamental_analysis(self, symbol: str, market: str) -> Dict[str, Any]:
        """基本面分析"""
        return {
            "financial_metrics": {
                "pe_ratio": "市盈率",
                "pb_ratio": "市净率",
                "roe": "净资产收益率",
                "revenue_growth": "营收增长率",
                "profit_growth": "利润增长率"
            },
            "business_analysis": {
                "industry_position": "行业地位",
                "competitive_advantage": "竞争优势",
                "business_model": "商业模式",
                "growth_prospects": "增长前景"
            },
            "financial_health": {
                "debt_ratio": "负债率",
                "current_ratio": "流动比率",
                "cash_flow": "现金流状况",
                "profitability": "盈利能力"
            },
            "fundamental_score": 0.4  # -1到1，偏向1表示基本面看好
        }
    
    def _sentiment_analysis(self, symbol: str, market: str) -> Dict[str, Any]:
        """情绪面分析"""
        return {
            "investor_sentiment": {
                "bullish_percentage": "看多比例",
                "bearish_percentage": "看空比例",
                "neutral_percentage": "中性比例",
                "sentiment_trend": "情绪趋势"
            },
            "market_attention": {
                "search_volume": "搜索量",
                "discussion_volume": "讨论量",
                "news_coverage": "新闻报道量",
                "social_media_mentions": "社交媒体提及"
            },
            "institutional_sentiment": {
                "analyst_ratings": "分析师评级",
                "target_price": "目标价",
                "institutional_holdings": "机构持仓",
                "insider_trading": "内部交易"
            },
            "sentiment_score": 0.2  # -1到1，偏向1表示情绪面看好
        }
    
    def _news_analysis(self, symbol: str, market: str) -> Dict[str, Any]:
        """新闻公告分析"""
        return {
            "recent_announcements": {
                "positive_news": ["利好新闻1", "利好新闻2"],
                "negative_news": ["利空新闻1", "利空新闻2"],
                "neutral_news": ["中性新闻1", "中性新闻2"]
            },
            "news_impact": {
                "positive_impact": "正面影响",
                "negative_impact": "负面影响",
                "overall_impact": "整体影响"
            },
            "news_score": 0.1  # -1到1，偏向1表示新闻面利好
        }
    
    def _generate_recommendation(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """生成投资建议"""
        # 计算综合得分
        technical_score = analysis["technical_analysis"]["technical_score"]
        fundamental_score = analysis["fundamental_analysis"]["fundamental_score"]
        sentiment_score = analysis["sentiment_analysis"]["sentiment_score"]
        news_score = analysis["news_analysis"]["news_score"]
        
        # 加权计算综合得分
        weights = {"technical": 0.3, "fundamental": 0.4, "sentiment": 0.2, "news": 0.1}
        overall_score = (
            technical_score * weights["technical"] +
            fundamental_score * weights["fundamental"] +
            sentiment_score * weights["sentiment"] +
            news_score * weights["news"]
        )
        
        # 生成建议
        if overall_score >= 0.5:
            recommendation = "强烈买入"
            risk_level = "中等"
        elif overall_score >= 0.2:
            recommendation = "买入"
            risk_level = "中等"
        elif overall_score >= -0.2:
            recommendation = "持有"
            risk_level = "中等"
        elif overall_score >= -0.5:
            recommendation = "卖出"
            risk_level = "较高"
        else:
            recommendation = "强烈卖出"
            risk_level = "高"
        
        return {
            "overall_score": overall_score,
            "recommendation": recommendation,
            "risk_level": risk_level,
            "target_price": "目标价格",
            "stop_loss": "止损位",
            "investment_horizon": "投资期限",
            "key_risks": ["风险1", "风险2", "风险3"],
            "investment_thesis": "投资逻辑",
            "detailed_recommendation": self._generate_detailed_recommendation(overall_score, analysis)
        }
    
    def _generate_detailed_recommendation(self, score: float, analysis: Dict[str, Any]) -> str:
        """生成详细投资建议"""
        if score >= 0.5:
            return """
            基于综合分析，该股票展现出强劲的投资价值：
            1. 技术面显示上升趋势，成交量配合良好
            2. 基本面稳健，财务状况良好，增长前景明确
            3. 市场情绪积极，机构关注度较高
            4. 建议分批建仓，控制仓位在总资产的10-15%
            """
        elif score >= 0.2:
            return """
            该股票具有较好的投资价值，但需注意风险：
            1. 技术面偏正面，但需关注关键阻力位
            2. 基本面良好，但估值需要进一步验证
            3. 市场情绪谨慎乐观，存在一定分歧
            4. 建议适度配置，仓位控制在5-10%
            """
        elif score >= -0.2:
            return """
            该股票投资价值中性，建议观望：
            1. 技术面震荡，方向不够明确
            2. 基本面一般，缺乏明显亮点
            3. 市场情绪中性，关注度不高
            4. 建议保持观望，等待更明确的信号
            """
        else:
            return """
            该股票存在较大风险，建议谨慎：
            1. 技术面偏弱，可能面临进一步调整
            2. 基本面存在隐忧，需要关注
            3. 市场情绪偏悲观，抛压较大
            4. 建议减仓或观望，避免重仓持有
            """


def professional_stock_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """专业股票分析函数"""
    analyzer = ProfessionalStockAnalyzer()
    analysis = analyzer.analyze_stock(symbol, company_name)
    
    # 返回结构化的分析结果
    return analysis


if __name__ == "__main__":
    # 测试专业分析工具
    analyzer = ProfessionalStockAnalyzer()
    
    # 测试不同市场的股票
    test_stocks = [
        ("000001", "平安银行"),
        ("00700", "腾讯控股"),
        ("AAPL", "苹果公司"),
        ("688256", "寒武纪")
    ]
    
    for symbol, name in test_stocks:
        print(f"\n{'='*60}")
        print(f"分析股票: {name}({symbol})")
        print('='*60)
        result = professional_stock_analysis(symbol, name)
        print(result)
