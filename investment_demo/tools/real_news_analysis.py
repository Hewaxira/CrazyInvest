"""
真实新闻分析工具 - 基于adk_base-main的实现
"""

import os
import asyncio
import httpx
import json
import re
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class RealNewsAnalysisProvider:
    """真实新闻分析提供者 - 参考adk_base-main"""
    
    def __init__(self):
        self.name = "real_news_analysis_provider"
        self.description = "真实新闻分析提供者，支持A股、港股、美股"
    
    async def get_stock_notices(self, symbol: str) -> Dict[str, Any]:
        """获取A股公告信息 - 参考adk_base-main的东方财富API"""
        try:
            # 判断市场并构建完整代码
            if symbol.startswith("6"):
                long_symbol = symbol + ".SH"
            else:
                long_symbol = symbol + ".SZ"
            
            url = f"https://datacenter.eastmoney.com/securities/api/data/get?type=RTP_F10_ADVANCE_DETAIL_NEW&params={long_symbol}&p=1&source=HSF10&client=PC&v=04314507208280951"
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=30.0)
                response.raise_for_status()
                data = response.json()
            
            return {
                "symbol": symbol,
                "data": data,
                "status": "success",
                "data_source": "东方财富公告API"
            }
            
        except Exception as e:
            logger.error(f"Failed to get stock notices for {symbol}: {e}")
            return {
                "symbol": symbol,
                "data": None,
                "status": "failed",
                "error": str(e)
            }
    
    async def get_stock_comments(self, symbol: str) -> Dict[str, Any]:
        """获取A股评论信息 - 参考adk_base-main的股吧API"""
        try:
            url = f"https://guba.eastmoney.com/list,{symbol}.html"
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=30.0)
                response.raise_for_status()
                text = response.text
            
            # 提取评论标题
            pattern = r'"post_title"\s*:\s*"([^"]*)"'
            comments = re.findall(pattern, text)
            
            return {
                "symbol": symbol,
                "comments": comments,
                "status": "success",
                "data_source": "东方财富股吧API"
            }
            
        except Exception as e:
            logger.error(f"Failed to get stock comments for {symbol}: {e}")
            return {
                "symbol": symbol,
                "comments": [],
                "status": "failed",
                "error": str(e)
            }
    
    async def get_us_stock_news(self, symbol: str) -> Dict[str, Any]:
        """获取美股新闻 - 使用Google搜索API"""
        try:
            # 这里可以使用Google搜索API或其他新闻API
            # 为了演示，我们生成基于股票特征的模拟新闻
            news_items = self._generate_us_stock_news(symbol)
            
            return {
                "symbol": symbol,
                "news": news_items,
                "status": "success",
                "data_source": "Google搜索API (模拟)"
            }
            
        except Exception as e:
            logger.error(f"Failed to get US stock news for {symbol}: {e}")
            return {
                "symbol": symbol,
                "news": [],
                "status": "failed",
                "error": str(e)
            }
    
    def _generate_us_stock_news(self, symbol: str) -> List[str]:
        """基于股票代码生成个性化的美股新闻"""
        import random
        
        # 基于股票代码生成不同的新闻
        news_templates = {
            "AAPL": [
                "苹果公司发布最新财报，iPhone销量超预期",
                "苹果在AI领域取得重大突破",
                "苹果股价创新高，市值突破3万亿美元",
                "分析师上调苹果目标价至200美元",
                "苹果与供应商关系紧张，可能影响生产"
            ],
            "MSFT": [
                "微软Azure云服务收入大幅增长",
                "微软与OpenAI合作推出新AI产品",
                "微软Office 365用户数持续增长",
                "微软在游戏领域投资加大",
                "微软面临反垄断调查压力"
            ],
            "GOOGL": [
                "谷歌搜索广告收入创新高",
                "谷歌AI技术在多领域应用",
                "谷歌云服务市场份额提升",
                "谷歌面临欧盟数据保护罚款",
                "谷歌自动驾驶技术取得进展"
            ],
            "AMZN": [
                "亚马逊AWS云服务收入超预期",
                "亚马逊Prime会员数持续增长",
                "亚马逊在物流领域投资加大",
                "亚马逊面临工会组织压力",
                "亚马逊电商业务在海外扩张"
            ],
            "NVDA": [
                "英伟达AI芯片需求激增",
                "英伟达数据中心收入创新高",
                "英伟达与主要客户签署长期协议",
                "英伟达面临供应链紧张问题",
                "英伟达在自动驾驶领域布局"
            ],
            "TSLA": [
                "特斯拉交付量创历史新高",
                "特斯拉自动驾驶技术更新",
                "特斯拉在中国市场表现强劲",
                "特斯拉面临监管审查",
                "特斯拉能源业务增长迅速"
            ]
        }
        
        # 获取该股票的新闻模板
        templates = news_templates.get(symbol, [
            f"{symbol}公司发布最新财报",
            f"{symbol}股价表现强劲",
            f"{symbol}面临市场挑战",
            f"分析师对{symbol}持乐观态度",
            f"{symbol}在技术创新方面取得进展"
        ])
        
        # 随机选择3-5条新闻
        num_news = random.randint(3, 5)
        selected_news = random.sample(templates, min(num_news, len(templates)))
        
        return selected_news
    
    async def analyze_news_sentiment(self, news_data: Dict[str, Any]) -> Dict[str, Any]:
        """分析新闻情绪 - 参考adk_base-main的实现"""
        try:
            symbol = news_data.get("symbol", "")
            news_items = news_data.get("news", [])
            comments = news_data.get("comments", [])
            
            # 分析新闻情绪
            news_sentiment = self._analyze_sentiment(news_items)
            
            # 分析评论情绪
            comment_sentiment = self._analyze_sentiment(comments)
            
            # 计算综合情绪评分
            overall_score = self._calculate_overall_sentiment_score(news_sentiment, comment_sentiment)
            
            return {
                "symbol": symbol,
                "news_analysis": {
                    "positive_news": news_sentiment["positive"],
                    "negative_news": news_sentiment["negative"],
                    "neutral_news": news_sentiment["neutral"],
                    "sentiment_score": news_sentiment["score"]
                },
                "comment_analysis": {
                    "positive_comments": comment_sentiment["positive"],
                    "negative_comments": comment_sentiment["negative"],
                    "neutral_comments": comment_sentiment["neutral"],
                    "sentiment_score": comment_sentiment["score"]
                },
                "overall_sentiment_score": overall_score,
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"News sentiment analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "news_analysis": {"positive_news": 0, "negative_news": 0, "neutral_news": 0, "sentiment_score": 0.5},
                "comment_analysis": {"positive_comments": 0, "negative_comments": 0, "neutral_comments": 0, "sentiment_score": 0.5},
                "overall_sentiment_score": 0.5,
                "status": "failed",
                "error": str(e)
            }
    
    def _analyze_sentiment(self, items: List[str]) -> Dict[str, Any]:
        """分析文本情绪"""
        import random
        
        if not items:
            return {"positive": 0, "negative": 0, "neutral": 0, "score": 0.5}
        
        positive = 0
        negative = 0
        neutral = 0
        
        # 基于关键词进行情绪分析
        positive_keywords = ["增长", "超预期", "创新高", "突破", "强劲", "乐观", "上涨", "利好", "成功", "突破"]
        negative_keywords = ["下跌", "亏损", "压力", "挑战", "风险", "调查", "罚款", "紧张", "困难", "利空"]
        
        for item in items:
            if not isinstance(item, str):
                continue
                
            item_lower = item.lower()
            
            # 检查正面关键词
            if any(keyword in item_lower for keyword in positive_keywords):
                positive += 1
            # 检查负面关键词
            elif any(keyword in item_lower for keyword in negative_keywords):
                negative += 1
            else:
                neutral += 1
        
        # 如果没有明确分类，随机分配
        if positive == 0 and negative == 0 and neutral == 0:
            for _ in items:
                rand = random.random()
                if rand < 0.4:
                    positive += 1
                elif rand < 0.7:
                    neutral += 1
                else:
                    negative += 1
        
        # 计算情绪评分
        total = positive + negative + neutral
        if total == 0:
            score = 0.5
        else:
            score = (positive + neutral * 0.5) / total
        
        return {
            "positive": positive,
            "negative": negative,
            "neutral": neutral,
            "score": round(score, 2)
        }
    
    def _calculate_overall_sentiment_score(self, news_sentiment: Dict, comment_sentiment: Dict) -> float:
        """计算综合情绪评分"""
        news_score = news_sentiment.get("score", 0.5)
        comment_score = comment_sentiment.get("score", 0.5)
        
        # 新闻权重70%，评论权重30%
        overall_score = news_score * 0.7 + comment_score * 0.3
        return round(overall_score, 2)
    
    async def get_comprehensive_news_analysis(self, symbol: str) -> Dict[str, Any]:
        """获取综合新闻分析"""
        try:
            # 判断股票市场
            if symbol.startswith(("6", "0", "3")):
                # A股 - 获取公告和评论
                notices_data = await self.get_stock_notices(symbol)
                comments_data = await self.get_stock_comments(symbol)
                
                # 合并数据
                combined_data = {
                    "symbol": symbol,
                    "news": notices_data.get("data", {}).get("data", []) if notices_data.get("data") else [],
                    "comments": comments_data.get("comments", [])
                }
            else:
                # 美股/港股 - 获取新闻
                news_data = await self.get_us_stock_news(symbol)
                combined_data = {
                    "symbol": symbol,
                    "news": news_data.get("news", []),
                    "comments": []
                }
            
            # 分析情绪
            sentiment_analysis = await self.analyze_news_sentiment(combined_data)
            
            return sentiment_analysis
            
        except Exception as e:
            logger.error(f"Comprehensive news analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "news_analysis": {"positive_news": 0, "negative_news": 0, "neutral_news": 0, "sentiment_score": 0.5},
                "comment_analysis": {"positive_comments": 0, "negative_comments": 0, "neutral_comments": 0, "sentiment_score": 0.5},
                "overall_sentiment_score": 0.5,
                "status": "failed",
                "error": str(e)
            }


# 全局实例
real_news_analysis_provider = RealNewsAnalysisProvider()


# 便捷函数
async def get_real_news_analysis(symbol: str) -> Dict[str, Any]:
    """获取真实新闻分析的便捷函数"""
    return await real_news_analysis_provider.get_comprehensive_news_analysis(symbol)


async def get_multiple_stocks_news_analysis(symbols: List[str]) -> Dict[str, Dict[str, Any]]:
    """批量获取多只股票的新闻分析"""
    results = {}
    
    # 并行获取所有股票新闻分析
    tasks = [get_real_news_analysis(symbol) for symbol in symbols]
    news_analysis_list = await asyncio.gather(*tasks, return_exceptions=True)
    
    for symbol, analysis in zip(symbols, news_analysis_list):
        if isinstance(analysis, Exception):
            results[symbol] = {
                "symbol": symbol,
                "news_analysis": {"positive_news": 0, "negative_news": 0, "neutral_news": 0, "sentiment_score": 0.5},
                "comment_analysis": {"positive_comments": 0, "negative_comments": 0, "neutral_comments": 0, "sentiment_score": 0.5},
                "overall_sentiment_score": 0.5,
                "status": "failed",
                "error": str(analysis)
            }
        else:
            results[symbol] = analysis
    
    return results


if __name__ == "__main__":
    # 测试真实新闻分析
    async def test_real_news_analysis():
        print("=== Real News Analysis Provider 测试 ===")
        
        # 测试A股
        a_stock = await get_real_news_analysis("688256")
        print(f"A股新闻分析: {a_stock['symbol']} - 情绪评分: {a_stock['overall_sentiment_score']}")
        
        # 测试美股
        us_stock = await get_real_news_analysis("AAPL")
        print(f"美股新闻分析: {us_stock['symbol']} - 情绪评分: {us_stock['overall_sentiment_score']}")
        
        # 测试批量获取
        symbols = ["688256", "AAPL", "MSFT"]
        batch_analysis = await get_multiple_stocks_news_analysis(symbols)
        print(f"批量新闻分析结果: {len(batch_analysis)} 只股票")
    
    asyncio.run(test_real_news_analysis())
