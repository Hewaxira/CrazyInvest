"""
MCP股票工具集成
模拟MCP服务器的股票数据获取功能
支持A股、港股、美股的历史数据、评论、公告获取
"""

import json
import re
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import random


class MCPStockTools:
    """MCP股票工具类"""
    
    def __init__(self):
        self.market_data = {
            'a_stock': {
                '688256': {  # 寒武纪
                    'name': '寒武纪-U',
                    'current_price': 623.5,
                    'price_change': 15.2,
                    'price_change_percent': 2.5,
                    'volume': 89300,
                    'market_cap': 250000000000,
                    'pe_ratio': 45.2,
                    'pb_ratio': 8.5
                },
                '000001': {  # 平安银行
                    'name': '平安银行',
                    'current_price': 12.8,
                    'price_change': -0.3,
                    'price_change_percent': -2.3,
                    'volume': 156000000,
                    'market_cap': 248000000000,
                    'pe_ratio': 4.2,
                    'pb_ratio': 0.6
                }
            },
            'hk_stock': {
                '00700': {  # 腾讯
                    'name': '腾讯控股',
                    'current_price': 285.6,
                    'price_change': 8.4,
                    'price_change_percent': 3.0,
                    'volume': 12500000,
                    'market_cap': 2700000000000,
                    'pe_ratio': 12.5,
                    'pb_ratio': 2.8
                }
            },
            'us_stock': {
                'AAPL': {  # 苹果
                    'name': 'Apple Inc.',
                    'current_price': 175.2,
                    'price_change': 2.1,
                    'price_change_percent': 1.2,
                    'volume': 45000000,
                    'market_cap': 2700000000000,
                    'pe_ratio': 28.5,
                    'pb_ratio': 8.2
                }
            }
        }
    
    def get_stock_hist(self, symbol: str, period: str = "daily", 
                      start_date: str = "", end_date: str = "") -> Dict[str, Any]:
        """获取股票历史数据"""
        market = self._identify_market(symbol)
        
        # 生成模拟历史数据
        base_price = self._get_base_price(symbol, market)
        if not base_price:
            return {"error": f"未找到股票 {symbol} 的数据"}
        
        # 生成最近30天的数据
        data = []
        current_date = datetime.now()
        for i in range(30):
            date = current_date - timedelta(days=i)
            # 模拟价格波动
            price_change = random.uniform(-0.05, 0.05)
            price = base_price * (1 + price_change)
            volume = random.randint(50000, 200000)
            
            data.append({
                "date": date.strftime("%Y-%m-%d"),
                "open": round(price * random.uniform(0.98, 1.02), 2),
                "high": round(price * random.uniform(1.01, 1.05), 2),
                "low": round(price * random.uniform(0.95, 0.99), 2),
                "close": round(price, 2),
                "volume": volume,
                "change": round(price - base_price, 2),
                "change_percent": round((price - base_price) / base_price * 100, 2)
            })
        
        return {
            "symbol": symbol,
            "period": period,
            "start_date": start_date,
            "end_date": end_date,
            "data": data,
            "summary": {
                "total_days": len(data),
                "avg_volume": sum(d["volume"] for d in data) // len(data),
                "price_range": {
                    "high": max(d["high"] for d in data),
                    "low": min(d["low"] for d in data)
                }
            }
        }
    
    def get_stock_comments(self, symbol: str) -> Dict[str, Any]:
        """获取股票评论"""
        market = self._identify_market(symbol)
        stock_info = self._get_stock_info(symbol, market)
        
        if not stock_info:
            return {"error": f"未找到股票 {symbol} 的信息"}
        
        # 模拟投资者评论
        comments = [
            {
                "user": "投资者A",
                "content": f"看好{stock_info['name']}的长期发展，技术实力强",
                "sentiment": "positive",
                "timestamp": "2025-01-20 10:30:00"
            },
            {
                "user": "投资者B", 
                "content": f"{stock_info['name']}估值偏高，需要谨慎",
                "sentiment": "negative",
                "timestamp": "2025-01-20 09:15:00"
            },
            {
                "user": "投资者C",
                "content": f"{stock_info['name']}近期走势不错，可以关注",
                "sentiment": "neutral",
                "timestamp": "2025-01-20 08:45:00"
            },
            {
                "user": "投资者D",
                "content": f"等待{stock_info['name']}回调后再考虑买入",
                "sentiment": "neutral",
                "timestamp": "2025-01-19 16:20:00"
            },
            {
                "user": "投资者E",
                "content": f"{stock_info['name']}基本面良好，值得长期持有",
                "sentiment": "positive",
                "timestamp": "2025-01-19 14:10:00"
            }
        ]
        
        # 计算情绪得分
        positive_count = sum(1 for c in comments if c["sentiment"] == "positive")
        negative_count = sum(1 for c in comments if c["sentiment"] == "negative")
        total_count = len(comments)
        
        sentiment_score = (positive_count - negative_count) / total_count if total_count > 0 else 0
        
        return {
            "symbol": symbol,
            "stock_name": stock_info['name'],
            "comments": comments,
            "sentiment_analysis": {
                "total_comments": total_count,
                "positive_comments": positive_count,
                "negative_comments": negative_count,
                "neutral_comments": total_count - positive_count - negative_count,
                "sentiment_score": round(sentiment_score, 2)
            }
        }
    
    def get_stock_notices(self, symbol: str) -> Dict[str, Any]:
        """获取股票公告"""
        market = self._identify_market(symbol)
        stock_info = self._get_stock_info(symbol, market)
        
        if not stock_info:
            return {"error": f"未找到股票 {symbol} 的信息"}
        
        # 模拟公司公告
        notices = [
            {
                "date": "2025-01-20",
                "title": f"{stock_info['name']}2024年年度业绩预告",
                "type": "业绩公告",
                "impact": "positive",
                "content": "预计2024年净利润同比增长50%以上"
            },
            {
                "date": "2025-01-18",
                "title": f"{stock_info['name']}重大合同公告",
                "type": "重大合同",
                "impact": "positive", 
                "content": "与某大型企业签署价值10亿元的合作协议"
            },
            {
                "date": "2025-01-15",
                "title": f"{stock_info['name']}股东减持计划",
                "type": "股东变动",
                "impact": "negative",
                "content": "控股股东计划减持不超过2%的股份"
            },
            {
                "date": "2025-01-12",
                "title": f"{stock_info['name']}董事会决议公告",
                "type": "董事会决议",
                "impact": "neutral",
                "content": "审议通过2025年度经营计划"
            }
        ]
        
        # 计算公告影响得分
        positive_count = sum(1 for n in notices if n["impact"] == "positive")
        negative_count = sum(1 for n in notices if n["impact"] == "negative")
        total_count = len(notices)
        
        impact_score = (positive_count - negative_count) / total_count if total_count > 0 else 0
        
        return {
            "symbol": symbol,
            "stock_name": stock_info['name'],
            "notices": notices,
            "impact_analysis": {
                "total_notices": total_count,
                "positive_notices": positive_count,
                "negative_notices": negative_count,
                "neutral_notices": total_count - positive_count - negative_count,
                "impact_score": round(impact_score, 2)
            }
        }
    
    def _identify_market(self, symbol: str) -> str:
        """识别股票市场"""
        clean_symbol = symbol.strip().upper()
        
        # A股模式
        if re.match(r'^6\d{5}$|^0\d{5}$|^002\d{3}$|^3\d{5}$|^688\d{3}$|^8\d{5}$', clean_symbol):
            return 'a_stock'
        elif clean_symbol.endswith('.SH') or clean_symbol.endswith('.SZ') or clean_symbol.endswith('.BJ'):
            return 'a_stock'
        
        # 港股模式
        elif re.match(r'^\d{4,5}$', clean_symbol) or clean_symbol.endswith('.HK'):
            return 'hk_stock'
        
        # 美股模式
        else:
            return 'us_stock'
    
    def _get_stock_info(self, symbol: str, market: str) -> Optional[Dict[str, Any]]:
        """获取股票基本信息"""
        clean_symbol = symbol.replace('.SH', '').replace('.SZ', '').replace('.BJ', '').replace('.HK', '')
        
        if market in self.market_data and clean_symbol in self.market_data[market]:
            return self.market_data[market][clean_symbol]
        return None
    
    def _get_base_price(self, symbol: str, market: str) -> Optional[float]:
        """获取基础价格"""
        stock_info = self._get_stock_info(symbol, market)
        return stock_info['current_price'] if stock_info else None


# MCP工具函数
def get_stock_hist(symbol: str, period: str = "daily", 
                  start_date: str = "", end_date: str = "") -> str:
    """获取股票历史数据"""
    tools = MCPStockTools()
    result = tools.get_stock_hist(symbol, period, start_date, end_date)
    
    if "error" in result:
        return f"❌ {result['error']}"
    
    # 格式化输出
    output = f"📈 {symbol} 历史数据 ({period})\n"
    output += f"📅 数据期间: {result['start_date']} 至 {result['end_date']}\n"
    output += f"📊 总交易日: {result['summary']['total_days']}天\n"
    output += f"💰 价格区间: {result['summary']['price_range']['low']} - {result['summary']['price_range']['high']}\n"
    output += f"📈 平均成交量: {result['summary']['avg_volume']:,}\n\n"
    
    # 显示最近5天数据
    output += "📋 最近5天数据:\n"
    for i, day_data in enumerate(result['data'][:5]):
        output += f"{i+1}. {day_data['date']}: 开盘{day_data['open']} 收盘{day_data['close']} "
        output += f"涨跌{day_data['change']:+.2f}({day_data['change_percent']:+.2f}%) 成交量{day_data['volume']:,}\n"
    
    return output


def get_stock_comments(symbol: str) -> str:
    """获取股票评论"""
    tools = MCPStockTools()
    result = tools.get_stock_comments(symbol)
    
    if "error" in result:
        return f"❌ {result['error']}"
    
    # 格式化输出
    output = f"💬 {result['stock_name']}({symbol}) 投资者评论\n"
    output += f"📊 情绪分析: 得分 {result['sentiment_analysis']['sentiment_score']:.2f}\n"
    output += f"😊 看多: {result['sentiment_analysis']['positive_comments']}条\n"
    output += f"😞 看空: {result['sentiment_analysis']['negative_comments']}条\n"
    output += f"😐 中性: {result['sentiment_analysis']['neutral_comments']}条\n\n"
    
    output += "📝 最新评论:\n"
    for comment in result['comments']:
        emoji = "😊" if comment['sentiment'] == 'positive' else "😞" if comment['sentiment'] == 'negative' else "😐"
        output += f"{emoji} {comment['user']}: {comment['content']}\n"
    
    return output


def get_stock_notices(symbol: str) -> str:
    """获取股票公告"""
    tools = MCPStockTools()
    result = tools.get_stock_notices(symbol)
    
    if "error" in result:
        return f"❌ {result['error']}"
    
    # 格式化输出
    output = f"📢 {result['stock_name']}({symbol}) 公司公告\n"
    output += f"📊 影响分析: 得分 {result['impact_analysis']['impact_score']:.2f}\n"
    output += f"✅ 利好: {result['impact_analysis']['positive_notices']}条\n"
    output += f"❌ 利空: {result['impact_analysis']['negative_notices']}条\n"
    output += f"📋 中性: {result['impact_analysis']['neutral_notices']}条\n\n"
    
    output += "📰 最新公告:\n"
    for notice in result['notices']:
        emoji = "✅" if notice['impact'] == 'positive' else "❌" if notice['impact'] == 'negative' else "📋"
        output += f"{emoji} {notice['date']} [{notice['type']}] {notice['title']}\n"
        output += f"   {notice['content']}\n"
    
    return output


if __name__ == "__main__":
    # 测试MCP工具
    print("=== MCP股票工具测试 ===")
    
    # 测试历史数据
    print("\n1. 测试历史数据:")
    print(get_stock_hist("688256", "daily", "2025-01-01", "2025-01-20"))
    
    # 测试评论
    print("\n2. 测试评论:")
    print(get_stock_comments("688256"))
    
    # 测试公告
    print("\n3. 测试公告:")
    print(get_stock_notices("688256"))
