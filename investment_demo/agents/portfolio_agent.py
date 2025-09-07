"""
投资组合智能体 - 参考adk_base-main的PortfolioAgent
"""

import asyncio
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class PortfolioAgent:
    """投资组合管理智能体"""
    
    def __init__(self):
        self.name = "portfolio_agent"
        self.description = "投资组合管理智能体，负责添加股票和管理投资组合"
        self.portfolio = {}  # 存储投资组合数据
    
    async def add_stocks(self, stocks_data: List[Dict[str, Any]], clear_existing: bool = True) -> Dict[str, Any]:
        """添加股票到投资组合"""
        logger.info(f"Adding {len(stocks_data)} stocks to portfolio (clear_existing={clear_existing})")
        
        try:
            # 如果选择清空现有投资组合
            if clear_existing:
                self.portfolio.clear()
                logger.info("Cleared existing portfolio")
            
            added_stocks = []
            
            for stock in stocks_data:
                symbol = stock.get("symbol", "")
                name = stock.get("name", "")
                quantity = stock.get("quantity", 0)
                
                if not symbol or quantity <= 0:
                    continue
                
                # 添加到投资组合
                self.portfolio[symbol] = {
                    "symbol": symbol,
                    "name": name,
                    "quantity": quantity,
                    "added_time": datetime.now().isoformat(),
                    "status": "active"
                }
                
                added_stocks.append({
                    "symbol": symbol,
                    "name": name,
                    "quantity": quantity
                })
            
            return {
                "status": "success",
                "message": f"成功添加 {len(added_stocks)} 只股票到投资组合",
                "added_stocks": added_stocks,
                "portfolio_size": len(self.portfolio),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to add stocks: {e}")
            return {
                "status": "failed",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
    
    async def get_portfolio(self) -> Dict[str, Any]:
        """获取投资组合信息"""
        try:
            portfolio_summary = {
                "total_stocks": len(self.portfolio),
                "stocks": list(self.portfolio.values()),
                "timestamp": datetime.now().isoformat()
            }
            
            return {
                "status": "success",
                "data": portfolio_summary,
                "message": f"投资组合包含 {len(self.portfolio)} 只股票"
            }
            
        except Exception as e:
            logger.error(f"Failed to get portfolio: {e}")
            return {
                "status": "failed",
                "error": str(e)
            }
    
    async def clear_portfolio(self) -> Dict[str, Any]:
        """清空投资组合"""
        try:
            cleared_count = len(self.portfolio)
            self.portfolio.clear()
            
            return {
                "status": "success",
                "message": f"成功清空投资组合，移除了 {cleared_count} 只股票",
                "cleared_count": cleared_count,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Failed to clear portfolio: {e}")
            return {
                "status": "failed",
                "error": str(e)
            }
    
    async def remove_stock(self, symbol: str) -> Dict[str, Any]:
        """从投资组合中移除股票"""
        try:
            if symbol in self.portfolio:
                removed_stock = self.portfolio.pop(symbol)
                return {
                    "status": "success",
                    "message": f"成功移除股票 {symbol}",
                    "removed_stock": removed_stock,
                    "timestamp": datetime.now().isoformat()
                }
            else:
                return {
                    "status": "failed",
                    "error": f"股票 {symbol} 不在投资组合中"
                }
                
        except Exception as e:
            logger.error(f"Failed to remove stock {symbol}: {e}")
            return {
                "status": "failed",
                "error": str(e)
            }
    
    def get_portfolio_symbols(self) -> List[str]:
        """获取投资组合中的所有股票代码"""
        return list(self.portfolio.keys())
    
    def get_portfolio_data(self) -> Dict[str, Any]:
        """获取投资组合原始数据"""
        return self.portfolio.copy()


# 全局投资组合智能体实例
portfolio_agent = PortfolioAgent()


# 便捷函数
async def add_stocks_to_portfolio(stocks_data: List[Dict[str, Any]], clear_existing: bool = True) -> Dict[str, Any]:
    """添加股票到投资组合的便捷函数"""
    return await portfolio_agent.add_stocks(stocks_data, clear_existing)

async def get_portfolio_info() -> Dict[str, Any]:
    """获取投资组合信息的便捷函数"""
    return await portfolio_agent.get_portfolio()

async def clear_portfolio() -> Dict[str, Any]:
    """清空投资组合的便捷函数"""
    return await portfolio_agent.clear_portfolio()

async def remove_stock_from_portfolio(symbol: str) -> Dict[str, Any]:
    """从投资组合中移除股票的便捷函数"""
    return await portfolio_agent.remove_stock(symbol)


if __name__ == "__main__":
    # 测试投资组合智能体
    async def test_portfolio_agent():
        print("=== Portfolio Agent 测试 ===")
        
        # 测试添加股票
        test_stocks = [
            {"symbol": "688256", "name": "寒武纪-U", "quantity": 1000},
            {"symbol": "000001", "name": "平安银行", "quantity": 2000},
            {"symbol": "AAPL", "name": "苹果公司", "quantity": 100}
        ]
        
        result = await add_stocks_to_portfolio(test_stocks)
        print(f"添加股票结果: {result['status']}")
        print(f"添加的股票数量: {len(result.get('added_stocks', []))}")
        
        # 测试获取投资组合
        portfolio_info = await get_portfolio_info()
        print(f"投资组合信息: {portfolio_info['status']}")
        print(f"投资组合股票数量: {portfolio_info['data']['total_stocks']}")
        
        # 测试移除股票
        remove_result = await remove_stock_from_portfolio("AAPL")
        print(f"移除股票结果: {remove_result['status']}")
    
    asyncio.run(test_portfolio_agent())
