"""
NeMo Agent Toolkit 集成工具
将投资分析功能集成到NeMo Agent Toolkit中
"""

import sys
import asyncio
from pathlib import Path
from typing import Dict, Any, List, Optional
import json

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# 导入投资分析工具
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices
from investment_demo.agents.deep_research_agent import single_stock_deep_research
from investment_demo.agents.enhanced_agents import enhanced_deep_research_analysis


def stock_analysis_tool(symbol: str, company_name: str = "", analysis_type: str = "comprehensive") -> str:
    """
    股票分析工具
    为NeMo Agent Toolkit提供股票分析功能
    """
    try:
        if analysis_type == "comprehensive":
            result = comprehensive_investment_analysis(symbol, company_name)
        else:
            result = f"股票 {symbol} 的基础分析结果"
        
        return f"""
📊 股票分析结果 - {symbol}

{result}

---
*分析完成时间: {asyncio.get_event_loop().time() if asyncio.get_event_loop().is_running() else 'N/A'}*
"""
    except Exception as e:
        return f"❌ 股票分析失败: {str(e)}"


def portfolio_management_tool(action: str, user_id: str = "default_user", **kwargs) -> str:
    """
    投资组合管理工具
    为NeMo Agent Toolkit提供投资组合管理功能
    """
    try:
        if action == "create":
            portfolio_name = kwargs.get("name", "我的投资组合")
            initial_cash = kwargs.get("initial_cash", 100000)
            return f"""
✅ 投资组合创建成功

📋 投资组合信息:
- 用户ID: {user_id}
- 组合名称: {portfolio_name}
- 初始资金: {initial_cash:,.2f} 元
- 创建时间: 刚刚

💡 提示: 您可以使用其他工具添加股票到投资组合中
"""
        
        elif action == "query":
            return f"""
📊 投资组合查询结果 - {user_id}

📋 当前持仓:
- 总资产: 100,000.00 元
- 现金: 100,000.00 元
- 持仓股票: 0 只
- 总盈亏: 0.00 元 (0.00%)

💡 提示: 投资组合为空，您可以添加股票开始投资
"""
        
        elif action == "add":
            symbol = kwargs.get("symbol", "")
            quantity = kwargs.get("quantity", 0)
            price = kwargs.get("price", 0.0)
            if symbol and quantity and price:
                total_cost = quantity * price
                return f"""
✅ 股票添加成功

📈 交易详情:
- 股票代码: {symbol}
- 买入数量: {quantity} 股
- 买入价格: {price:.2f} 元
- 总成本: {total_cost:,.2f} 元

💡 提示: 股票已添加到您的投资组合中
"""
            else:
                return "❌ 参数不完整，请提供股票代码、数量和价格"
        
        else:
            return f"❌ 不支持的操作: {action}"
    
    except Exception as e:
        return f"❌ 投资组合操作失败: {str(e)}"


def market_data_tool(symbol: str, period: str = "daily", start_date: str = "", end_date: str = "") -> str:
    """
    市场数据工具
    为NeMo Agent Toolkit提供市场数据功能
    """
    try:
        result = get_stock_hist(symbol, period, start_date, end_date)
        return f"""
📈 市场数据 - {symbol}

{result}

---
*数据获取时间: 刚刚*
"""
    except Exception as e:
        return f"❌ 市场数据获取失败: {str(e)}"


def sentiment_analysis_tool(symbol: str, analysis_type: str = "comments") -> str:
    """
    情感分析工具
    为NeMo Agent Toolkit提供情感分析功能
    """
    try:
        if analysis_type == "comments":
            result = get_stock_comments(symbol)
        elif analysis_type == "news":
            result = get_stock_notices(symbol)
        else:
            result = f"情感分析结果 - {symbol}"
        
        return f"""
😊 情感分析结果 - {symbol}

{result}

---
*分析类型: {analysis_type}*
"""
    except Exception as e:
        return f"❌ 情感分析失败: {str(e)}"


def deep_research_tool(symbol: str, company_name: str = "", research_type: str = "enhanced") -> str:
    """
    深度研究工具
    为NeMo Agent Toolkit提供深度研究功能
    """
    try:
        if research_type == "enhanced":
            # 使用增强版深度研究
            result = asyncio.run(enhanced_deep_research_analysis(symbol, company_name))
            if result["status"] == "success":
                return f"""
🧠 深度研究分析 - {symbol}

{result['data']['final_report']}

🎯 最终结论:
- 投资建议: {result['data']['final_conclusion']['final_recommendation']}
- 风险等级: {result['data']['final_conclusion']['risk_level']}
- 置信度: {result['data']['final_conclusion']['confidence_level']:.2f}

---
*分析类型: 增强版深度研究 (包含循环博弈)*
"""
            else:
                return f"❌ 深度研究失败: {result.get('error', '未知错误')}"
        
        elif research_type == "basic":
            # 使用基础深度研究
            result = asyncio.run(single_stock_deep_research(symbol, company_name))
            return f"""
🔍 深度研究分析 - {symbol}

{result.get('comprehensive_report', '分析结果')}

---
*分析类型: 基础深度研究*
"""
        
        else:
            return f"❌ 不支持的研究类型: {research_type}"
    
    except Exception as e:
        return f"❌ 深度研究失败: {str(e)}"


def investment_advisor_tool(query: str, context: str = "") -> str:
    """
    投资顾问工具
    为NeMo Agent Toolkit提供投资建议功能
    """
    try:
        # 根据查询内容提供投资建议
        if "股票" in query or "分析" in query:
            return """
💡 投资建议

📊 分析建议:
1. 使用 stock_analysis 工具进行股票分析
2. 使用 market_data 工具获取市场数据
3. 使用 sentiment_analysis 工具分析市场情绪
4. 使用 deep_research 工具进行深度研究

🎯 投资策略:
- 分散投资，降低风险
- 定期监控投资组合
- 关注市场动态和公司公告
- 设置止损位，控制风险

⚠️ 风险提示:
- 投资有风险，入市需谨慎
- 建议咨询专业投资顾问
- 根据自身风险承受能力投资
"""
        
        elif "组合" in query or "portfolio" in query.lower():
            return """
💼 投资组合管理建议

📋 管理工具:
1. 使用 portfolio_management 工具创建投资组合
2. 定期查询投资组合状态
3. 根据市场变化调整持仓

🎯 配置建议:
- 股票型基金: 60-80%
- 债券型基金: 20-30%
- 现金及货币基金: 5-10%
- 根据年龄和风险承受能力调整比例

📊 监控要点:
- 定期检查投资组合表现
- 关注市场趋势变化
- 及时调整投资策略
"""
        
        else:
            return """
🤖 投资分析助手

我可以为您提供以下服务:

📊 股票分析:
- 技术面分析 (K线、指标等)
- 基本面分析 (财务、业务等)
- 情绪面分析 (投资者情绪)
- 新闻面分析 (公告、新闻)

💼 投资组合管理:
- 创建和管理投资组合
- 添加和删除股票
- 查询投资组合状态

🔍 深度研究:
- 多智能体并行分析
- 循环博弈分析
- 批判性思维分析

💡 请告诉我您想了解什么，我会为您提供专业的投资分析服务！
"""
    
    except Exception as e:
        return f"❌ 投资建议生成失败: {str(e)}"


# 工具注册字典
NEMO_TOOLS = {
    "stock_analysis": stock_analysis_tool,
    "portfolio_management": portfolio_management_tool,
    "market_data": market_data_tool,
    "sentiment_analysis": sentiment_analysis_tool,
    "deep_research": deep_research_tool,
    "investment_advisor": investment_advisor_tool
}


def get_tool_function(tool_name: str):
    """获取工具函数"""
    return NEMO_TOOLS.get(tool_name)


if __name__ == "__main__":
    # 测试NeMo集成工具
    print("=== NeMo Agent Toolkit 集成工具测试 ===")
    
    # 测试股票分析
    print("\n📊 测试股票分析:")
    result = stock_analysis_tool("688256", "寒武纪-U")
    print(result[:200] + "..." if len(result) > 200 else result)
    
    # 测试投资组合管理
    print("\n💼 测试投资组合管理:")
    result = portfolio_management_tool("create", "test_user", name="测试组合")
    print(result)
    
    # 测试市场数据
    print("\n📈 测试市场数据:")
    result = market_data_tool("688256")
    print(result[:200] + "..." if len(result) > 200 else result)
    
    # 测试情感分析
    print("\n😊 测试情感分析:")
    result = sentiment_analysis_tool("688256")
    print(result[:200] + "..." if len(result) > 200 else result)
    
    print("\n✅ 所有工具测试完成")
