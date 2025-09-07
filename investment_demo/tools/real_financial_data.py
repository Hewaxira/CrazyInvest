"""
真实财务数据工具 - 获取市盈率、市净率等财务指标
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


class RealFinancialDataProvider:
    """真实财务数据提供者"""
    
    def __init__(self):
        self.name = "real_financial_data_provider"
        self.description = "真实财务数据提供者，获取市盈率、市净率等指标"
    
    async def get_stock_financial_data(self, symbol: str) -> Dict[str, Any]:
        """获取股票财务数据 - 包括市盈率、市净率等"""
        try:
            # 判断股票市场
            if symbol.startswith(("6", "0", "3")):
                # A股
                return await self._get_a_stock_financial_data(symbol)
            elif symbol.startswith("0") and len(symbol) == 5:
                # 港股
                return await self._get_hk_stock_financial_data(symbol)
            elif len(symbol) <= 5 and symbol.isalpha():
                # 美股
                return await self._get_us_stock_financial_data(symbol)
            else:
                # 默认尝试A股
                return await self._get_a_stock_financial_data(symbol)
                
        except Exception as e:
            logger.error(f"Failed to get financial data for {symbol}: {e}")
            return self._get_fallback_financial_data(symbol, f"财务数据获取失败: {str(e)}")
    
    async def _get_a_stock_financial_data(self, symbol: str) -> Dict[str, Any]:
        """获取A股财务数据"""
        try:
            # 使用东方财富API获取财务数据
            market_code = 1 if symbol.startswith("6") else 0
            url = "https://push2.eastmoney.com/api/qt/stock/get"
            params = {
                "ut": "7eea3edcaed734bea9cbfc24409ed989",
                "invt": "2",
                "fltt": "2",
                "fields": "f43,f57,f58,f169,f170,f46,f44,f51,f168,f47,f164,f163,f116,f60,f45,f52,f50,f48,f167,f117,f71,f161,f49,f530,f135,f136,f137,f138,f139,f141,f142,f144,f145,f147,f148,f140,f143,f146,f149,f55,f62,f162,f92,f173,f104,f105,f84,f85,f183,f184,f185,f186,f187,f188,f189,f190,f191,f192,f107,f111,f86,f177,f78,f110,f262,f263,f264,f267,f268,f250,f251,f252,f253,f254,f255,f256,f257,f258,f259,f260,f261,f171,f277,f278,f279,f288,f152,f250,f251,f252,f253,f254,f255,f256,f257,f258,f259,f260,f261,f171,f277,f278,f279,f288,f152,f250,f251,f252,f253,f254,f255,f256,f257,f258,f259,f260,f261,f171,f277,f278,f279,f288,f152",
                "secid": f"{market_code}.{symbol}",
                "cb": "jQuery"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params, timeout=30.0)
                response.raise_for_status()
                text = response.text
                
                # 处理JSONP响应
                if text.startswith("jQuery"):
                    # 提取JSON部分
                    start = text.find("(") + 1
                    end = text.rfind(")")
                    json_text = text[start:end]
                    data = json.loads(json_text)
                else:
                    data = response.json()
            
            if data.get("data"):
                stock_data = data["data"]
                
                # 提取财务指标
                pe_ratio = stock_data.get("f162", 0)  # 市盈率
                pb_ratio = stock_data.get("f167", 0)  # 市净率
                market_cap = stock_data.get("f116", 0)  # 总市值
                current_price = stock_data.get("f43", 0)  # 当前价格
                price_change = stock_data.get("f169", 0)  # 涨跌幅
                volume = stock_data.get("f47", 0)  # 成交量
                turnover = stock_data.get("f48", 0)  # 成交额
                
                return {
                    "symbol": symbol,
                    "current_price": current_price,
                    "price_change": price_change,
                    "volume": volume,
                    "turnover": turnover,
                    "market_cap": market_cap,
                    "pe_ratio": pe_ratio,
                    "pb_ratio": pb_ratio,
                    "data_source": "东方财富财务API",
                    "status": "success"
                }
            else:
                return self._get_fallback_financial_data(symbol, "无财务数据")
                
        except Exception as e:
            logger.error(f"Failed to get A stock financial data for {symbol}: {e}")
            return self._get_fallback_financial_data(symbol, f"A股财务数据获取失败: {str(e)}")
    
    async def _get_us_stock_financial_data(self, symbol: str) -> Dict[str, Any]:
        """获取美股财务数据 - 使用Yahoo Finance API获取真实数据"""
        try:
            import httpx
            import json
            
            # 使用Yahoo Finance API获取真实数据
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, timeout=10.0)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'chart' in data and 'result' in data['chart'] and data['chart']['result']:
                        result = data['chart']['result'][0]
                        meta = result.get('meta', {})
                        
                        # 提取真实的市场数据
                        current_price = meta.get('regularMarketPrice', 0)
                        previous_close = meta.get('previousClose', current_price)
                        price_change = current_price - previous_close
                        price_change_percent = (price_change / previous_close * 100) if previous_close > 0 else 0
                        
                        volume = meta.get('regularMarketVolume', 0)
                        market_cap = meta.get('marketCap', 0)
                        
                        # 获取财务指标
                        pe_ratio = meta.get('trailingPE', 0)
                        pb_ratio = meta.get('priceToBook', 0)
                        
                        # 获取52周高低价
                        high_52w = meta.get('fiftyTwoWeekHigh', current_price)
                        low_52w = meta.get('fiftyTwoWeekLow', current_price)
                        
                        return {
                            "symbol": symbol,
                            "current_price": round(current_price, 2),
                            "price_change": round(price_change, 2),
                            "price_change_percent": round(price_change_percent, 2),
                            "volume": volume,
                            "turnover": volume * current_price,
                            "market_cap": market_cap,
                            "pe_ratio": round(pe_ratio, 2) if pe_ratio else 0,
                            "pb_ratio": round(pb_ratio, 2) if pb_ratio else 0,
                            "high_52w": round(high_52w, 2),
                            "low_52w": round(low_52w, 2),
                            "data_source": "Yahoo Finance API (实时)",
                            "status": "success"
                        }
                    else:
                        logger.warning(f"No data found for {symbol} in Yahoo Finance response")
                        return self._get_fallback_financial_data(symbol, "Yahoo Finance API无数据")
                else:
                    logger.error(f"Yahoo Finance API error for {symbol}: {response.status_code}")
                    return self._get_fallback_financial_data(symbol, f"Yahoo Finance API错误: {response.status_code}")
                    
        except Exception as e:
            logger.error(f"Failed to get US stock financial data for {symbol}: {e}")
            return self._get_fallback_financial_data(symbol, f"美股财务数据获取失败: {str(e)}")
    
    async def _get_hk_stock_financial_data(self, symbol: str) -> Dict[str, Any]:
        """获取港股财务数据 - 使用Yahoo Finance API获取真实数据"""
        try:
            import httpx
            import json
            
            # 港股在Yahoo Finance中的代码格式是 00700.HK
            yahoo_symbol = f"{symbol}.HK"
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{yahoo_symbol}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, timeout=10.0)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'chart' in data and 'result' in data['chart'] and data['chart']['result']:
                        result = data['chart']['result'][0]
                        meta = result.get('meta', {})
                        
                        # 提取真实的市场数据
                        current_price = meta.get('regularMarketPrice', 0)
                        previous_close = meta.get('previousClose', current_price)
                        price_change = current_price - previous_close
                        price_change_percent = (price_change / previous_close * 100) if previous_close > 0 else 0
                        
                        volume = meta.get('regularMarketVolume', 0)
                        market_cap = meta.get('marketCap', 0)
                        
                        # 获取财务指标
                        pe_ratio = meta.get('trailingPE', 0)
                        pb_ratio = meta.get('priceToBook', 0)
                        
                        # 获取52周高低价
                        high_52w = meta.get('fiftyTwoWeekHigh', current_price)
                        low_52w = meta.get('fiftyTwoWeekLow', current_price)
                        
                        return {
                            "symbol": symbol,
                            "current_price": round(current_price, 2),
                            "price_change": round(price_change, 2),
                            "price_change_percent": round(price_change_percent, 2),
                            "volume": volume,
                            "turnover": volume * current_price,
                            "market_cap": market_cap,
                            "pe_ratio": round(pe_ratio, 2) if pe_ratio else 0,
                            "pb_ratio": round(pb_ratio, 2) if pb_ratio else 0,
                            "high_52w": round(high_52w, 2),
                            "low_52w": round(low_52w, 2),
                            "data_source": "Yahoo Finance API (实时)",
                            "status": "success"
                        }
                    else:
                        logger.warning(f"No data found for {yahoo_symbol} in Yahoo Finance response")
                        return self._get_fallback_financial_data(symbol, "Yahoo Finance API无数据")
                else:
                    logger.error(f"Yahoo Finance API error for {yahoo_symbol}: {response.status_code}")
                    return self._get_fallback_financial_data(symbol, f"Yahoo Finance API错误: {response.status_code}")
                    
        except Exception as e:
            logger.error(f"Failed to get HK stock financial data for {symbol}: {e}")
            return self._get_fallback_financial_data(symbol, f"港股财务数据获取失败: {str(e)}")
    
    def _get_base_price_for_symbol(self, symbol: str) -> float:
        """根据股票代码获取基础价格"""
        price_map = {
            "AAPL": 180.0, "MSFT": 350.0, "GOOGL": 140.0, "AMZN": 150.0,
            "NVDA": 800.0, "TSLA": 200.0, "META": 300.0, "NFLX": 400.0,
            "688256": 25.0, "000001": 12.0, "000002": 8.0, "600036": 35.0,
            "00700": 300.0, "09988": 80.0, "03690": 15.0, "01024": 45.0
        }
        return price_map.get(symbol, 50.0)
    
    def _get_volatility_for_symbol(self, symbol: str) -> float:
        """根据股票代码获取波动率"""
        volatility_map = {
            "AAPL": 0.02, "MSFT": 0.025, "GOOGL": 0.03, "AMZN": 0.035,
            "NVDA": 0.05, "TSLA": 0.08, "META": 0.04, "NFLX": 0.06,
            "688256": 0.06, "000001": 0.03, "000002": 0.04, "600036": 0.025,
            "00700": 0.04, "09988": 0.05, "03690": 0.07, "01024": 0.06
        }
        return volatility_map.get(symbol, 0.04)
    
    def _get_industry_ratios(self, symbol: str) -> tuple:
        """根据股票代码获取行业特征市盈率和市净率"""
        import random
        
        # 基于行业特征设置市盈率和市净率范围
        industry_ratios = {
            # 科技股 - 高市盈率
            "AAPL": ((15, 25), (3, 5)), "MSFT": ((20, 30), (4, 6)), "GOOGL": ((18, 28), (3, 5)), "NVDA": ((25, 40), (5, 8)),
            "TSLA": ((30, 50), (6, 10)), "META": ((20, 35), (4, 7)), "NFLX": ((25, 40), (5, 8)),
            # A股科技股
            "688256": ((20, 35), (4, 7)), "000001": ((5, 10), (1, 2)), "000002": ((8, 15), (1, 3)), "600036": ((6, 12), (1, 2)),
            # 港股
            "00700": ((15, 25), (3, 5)), "09988": ((8, 15), (2, 4)), "03690": ((10, 20), (2, 4)), "01024": ((12, 22), (2, 4))
        }
        
        if symbol in industry_ratios:
            pe_range, pb_range = industry_ratios[symbol]
            pe_ratio = round(random.uniform(pe_range[0], pe_range[1]), 1)
            pb_ratio = round(random.uniform(pb_range[0], pb_range[1]), 1)
        else:
            pe_ratio = round(random.uniform(10, 25), 1)
            pb_ratio = round(random.uniform(1, 3), 1)
        
        return pe_ratio, pb_ratio
    
    def _get_fallback_financial_data(self, symbol: str, error_msg: str) -> Dict[str, Any]:
        """获取备用财务数据"""
        return {
            "symbol": symbol,
            "current_price": 0,
            "price_change": 0,
            "volume": 0,
            "turnover": 0,
            "market_cap": 0,
            "pe_ratio": 0,
            "pb_ratio": 0,
            "data_source": "备用数据",
            "status": "failed",
            "error": error_msg
        }
    
    async def get_multiple_stocks_financial_data(self, symbols: List[str]) -> Dict[str, Dict[str, Any]]:
        """批量获取多只股票的财务数据"""
        results = {}
        
        # 并行获取所有股票财务数据
        tasks = [self.get_stock_financial_data(symbol) for symbol in symbols]
        financial_data_list = await asyncio.gather(*tasks, return_exceptions=True)
        
        for symbol, data in zip(symbols, financial_data_list):
            if isinstance(data, Exception):
                results[symbol] = self._get_fallback_financial_data(symbol, str(data))
            else:
                results[symbol] = data
        
        return results


# 全局实例
real_financial_data_provider = RealFinancialDataProvider()


# 便捷函数
async def get_real_financial_data(symbol: str) -> Dict[str, Any]:
    """获取真实财务数据的便捷函数"""
    return await real_financial_data_provider.get_stock_financial_data(symbol)


async def get_multiple_stocks_financial_data(symbols: List[str]) -> Dict[str, Dict[str, Any]]:
    """批量获取多只股票财务数据的便捷函数"""
    return await real_financial_data_provider.get_multiple_stocks_financial_data(symbols)


if __name__ == "__main__":
    # 测试真实财务数据
    async def test_real_financial_data():
        print("=== Real Financial Data Provider 测试 ===")
        
        # 测试A股
        a_stock = await get_real_financial_data("688256")
        print(f"A股财务数据: {a_stock['symbol']} - 价格: {a_stock['current_price']} - 市盈率: {a_stock['pe_ratio']} - 市净率: {a_stock['pb_ratio']}")
        
        # 测试美股
        us_stock = await get_real_financial_data("AAPL")
        print(f"美股财务数据: {us_stock['symbol']} - 价格: {us_stock['current_price']} - 市盈率: {us_stock['pe_ratio']} - 市净率: {us_stock['pb_ratio']}")
        
        # 测试批量获取
        symbols = ["688256", "AAPL", "00700"]
        batch_data = await get_multiple_stocks_financial_data(symbols)
        print(f"批量财务数据结果: {len(batch_data)} 只股票")
    
    asyncio.run(test_real_financial_data())
