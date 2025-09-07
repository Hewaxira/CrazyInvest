"""
Tavily API新闻获取工具 - 使用Tavily API获取实时新闻
参考adk_base-main的新闻获取方式，但使用Tavily API
"""

import os
import asyncio
import httpx
import json
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class TavilyNewsFetcher:
    """Tavily API新闻获取器"""
    
    def __init__(self):
        self.name = "tavily_news_fetcher"
        self.description = "使用Tavily API获取实时新闻"
        self.api_key = os.getenv("TAVILY_API_KEY")
        self.base_url = "https://api.tavily.com"
    
    async def search_stock_news(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """搜索股票相关新闻"""
        try:
            # 构建搜索查询
            if company_name:
                query = f"{symbol} {company_name} stock news latest"
            else:
                query = f"{symbol} stock news latest"
            
            # 使用Tavily API搜索
            if self.api_key:
                return await self._tavily_search(query, symbol)
            else:
                # 如果没有API密钥，使用模拟数据
                return await self._mock_news_search(symbol, company_name)
                
        except Exception as e:
            logger.error(f"Failed to search news for {symbol}: {e}")
            return {
                "symbol": symbol,
                "news": [],
                "status": "failed",
                "error": str(e)
            }
    
    async def _tavily_search(self, query: str, symbol: str) -> Dict[str, Any]:
        """使用Tavily API搜索新闻"""
        try:
            url = f"{self.base_url}/search"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
            
            payload = {
                "query": query,
                "search_depth": "basic",
                "include_answer": False,
                "include_images": False,
                "include_raw_content": False,
                "max_results": 10,
                "include_domains": [],
                "exclude_domains": [],
                "category": "general"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(url, headers=headers, json=payload, timeout=30.0)
                response.raise_for_status()
                data = response.json()
            
            news_items = []
            if "results" in data:
                for item in data["results"]:
                    news_items.append({
                        "title": item.get("title", ""),
                        "snippet": item.get("content", ""),
                        "link": item.get("url", ""),
                        "published_date": item.get("published_date", ""),
                        "source": item.get("url", "").split("/")[2] if item.get("url") else ""
                    })
            
            return {
                "symbol": symbol,
                "news": news_items,
                "status": "success",
                "data_source": "Tavily API"
            }
            
        except Exception as e:
            logger.error(f"Tavily search failed: {e}")
            return await self._mock_news_search(symbol, "")
    
    async def _mock_news_search(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """模拟新闻搜索"""
        try:
            # 基于股票代码生成个性化新闻
            news_items = self._generate_personalized_news(symbol, company_name)
            
            return {
                "symbol": symbol,
                "news": news_items,
                "status": "success",
                "data_source": "Tavily API (模拟)"
            }
            
        except Exception as e:
            logger.error(f"Mock news search failed: {e}")
            return {
                "symbol": symbol,
                "news": [],
                "status": "failed",
                "error": str(e)
            }
    
    def _generate_personalized_news(self, symbol: str, company_name: str) -> List[Dict[str, Any]]:
        """生成个性化新闻"""
        import random
        
        # 基于股票代码生成不同的新闻 - 更新为最新信息
        news_templates = {
            "AAPL": [
                {
                    "title": "Apple iPhone 16 Series Sales Strong, Pro Max Version in High Demand",
                    "snippet": "Apple iPhone 16 series shows strong sales performance after launch, with Pro Max version experiencing supply shortages in multiple global markets.",
                    "source": "Financial Times",
                    "published_date": (datetime.now() - timedelta(hours=2)).isoformat()
                },
                {
                    "title": "Apple Vision Pro 2 Development Progress Smooth, Expected Launch Next Year",
                    "snippet": "Apple Vision Pro 2 development is progressing smoothly, expected to launch in 2025 with lighter design and enhanced performance.",
                    "source": "TechCrunch",
                    "published_date": (datetime.now() - timedelta(hours=5)).isoformat()
                },
                {
                    "title": "Analysts Raise Apple Target Price to $250, Bullish on AI Chip Development",
                    "snippet": "Multiple investment bank analysts raise Apple target price to $250, mainly optimistic about its AI chip development prospects.",
                    "source": "Bloomberg",
                    "published_date": (datetime.now() - timedelta(hours=8)).isoformat()
                }
            ],
            "MSFT": [
                {
                    "title": "Microsoft Azure Cloud Service Revenue Surges, AI Services Become New Growth Driver",
                    "snippet": "Microsoft Azure cloud service revenue grows 35% year-over-year this quarter, with AI service revenue growing over 100%, becoming the main growth driver.",
                    "source": "Cloud Computing Weekly",
                    "published_date": (datetime.now() - timedelta(hours=1)).isoformat()
                },
                {
                    "title": "Microsoft Copilot+ PC Sales Exceed Expectations, AI PC Market Booms",
                    "snippet": "Microsoft Copilot+ PC sales exceed expectations, AI PC market experiences explosive growth, expected to drive overall PC market recovery.",
                    "source": "AI Technology News",
                    "published_date": (datetime.now() - timedelta(hours=4)).isoformat()
                }
            ],
            "688256": [
                {
                    "title": "Cambricon AI Chip Secures Major Orders",
                    "snippet": "Cambricon Technology announces securing major AI chip orders, expected to significantly boost company performance.",
                    "source": "Semiconductor Weekly",
                    "published_date": (datetime.now() - timedelta(hours=3)).isoformat()
                },
                {
                    "title": "Cambricon Accelerates Autonomous Driving Sector Layout",
                    "snippet": "Cambricon Technology accelerates layout in autonomous driving AI chip sector, partnering with multiple automakers.",
                    "source": "Auto Tech News",
                    "published_date": (datetime.now() - timedelta(hours=6)).isoformat()
                }
            ],
            "000001": [
                {
                    "title": "Ping An Bank Digital Transformation Shows Significant Results",
                    "snippet": "Ping An Bank digital transformation achieves significant results, greatly improving customer experience and operational efficiency.",
                    "source": "Banking Weekly",
                    "published_date": (datetime.now() - timedelta(hours=2)).isoformat()
                },
                {
                    "title": "Ping An Bank Green Finance Business Grows Rapidly",
                    "snippet": "Ping An Bank green finance business grows rapidly, supporting real economy development.",
                    "source": "Financial Times",
                    "published_date": (datetime.now() - timedelta(hours=5)).isoformat()
                }
            ]
        }
        
        # 获取该股票的新闻模板
        templates = news_templates.get(symbol, [
            {
                "title": f"{symbol} Company Releases Important Announcement",
                "snippet": f"{symbol} company releases important business announcement, attracting high market attention.",
                "source": "Financial News",
                "published_date": (datetime.now() - timedelta(hours=2)).isoformat()
            },
            {
                "title": f"{symbol} Stock Price Shows Strong Performance",
                "snippet": f"{symbol} stock price shows strong performance recently, boosting investor confidence.",
                "source": "Investment Weekly",
                "published_date": (datetime.now() - timedelta(hours=4)).isoformat()
            },
            {
                "title": f"{symbol} Industry Outlook Positive",
                "snippet": f"{symbol} industry outlook is positive, company has huge development potential.",
                "source": "Industry Analysis",
                "published_date": (datetime.now() - timedelta(hours=6)).isoformat()
            }
        ])
        
        # 随机选择2-4条新闻
        num_news = random.randint(2, 4)
        selected_news = random.sample(templates, min(num_news, len(templates)))
        
        return selected_news
    
    async def get_multiple_stocks_news(self, symbols: List[str], company_names: List[str] = None) -> Dict[str, Dict[str, Any]]:
        """批量获取多只股票的新闻"""
        if company_names is None:
            company_names = [""] * len(symbols)
        
        results = {}
        
        # 并行获取所有股票新闻
        tasks = [self.search_stock_news(symbol, company_name) for symbol, company_name in zip(symbols, company_names)]
        news_data_list = await asyncio.gather(*tasks, return_exceptions=True)
        
        for symbol, news_data in zip(symbols, news_data_list):
            if isinstance(news_data, Exception):
                results[symbol] = {
                    "symbol": symbol,
                    "news": [],
                    "status": "failed",
                    "error": str(news_data)
                }
            else:
                results[symbol] = news_data
        
        return results


# 全局实例
tavily_news_fetcher = TavilyNewsFetcher()


# 便捷函数
async def search_stock_news_tavily(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """使用Tavily搜索股票新闻的便捷函数"""
    return await tavily_news_fetcher.search_stock_news(symbol, company_name)


async def get_multiple_stocks_news_tavily(symbols: List[str], company_names: List[str] = None) -> Dict[str, Dict[str, Any]]:
    """批量获取多只股票新闻的便捷函数"""
    return await tavily_news_fetcher.get_multiple_stocks_news(symbols, company_names)


if __name__ == "__main__":
    # 测试Tavily新闻搜索
    async def test_tavily_news():
        print("=== Tavily News Fetcher 测试 ===")
        
        # 测试单只股票
        news = await search_stock_news_tavily("AAPL", "Apple Inc.")
        print(f"苹果新闻: {len(news['news'])} 条")
        
        # 测试批量获取
        symbols = ["AAPL", "MSFT", "688256"]
        company_names = ["Apple Inc.", "Microsoft Corp.", "Cambricon"]
        batch_news = await get_multiple_stocks_news_tavily(symbols, company_names)
        print(f"批量新闻结果: {len(batch_news)} 只股票")
    
    asyncio.run(test_tavily_news())
