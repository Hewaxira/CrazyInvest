"""
ADK风格的NeMo Agent Toolkit集成工具
将Google ADK的优秀模式集成到NeMo Agent Toolkit中
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
import sys
import os

# 添加项目路径
project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
sys.path.insert(0, project_root)

# 导入我们的模块
from investment_demo.agents.adk_integration import ADKIntegratedAgent
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.agents.enhanced_agents import enhanced_deep_research_analysis


class ADKNemoTools:
    """
    ADK风格的NeMo Agent Toolkit工具集
    提供专业的多智能体协作分析功能
    """
    
    def __init__(self):
        self.adk_agent = ADKIntegratedAgent()
        self.session_state = {}
    
    async def adk_portfolio_analysis(self, symbols: str, analysis_type: str = "comprehensive") -> str:
        """
        ADK风格的投资组合分析工具
        为NeMo Agent Toolkit提供专业的多智能体分析
        """
        try:
            # 解析股票代码
            symbol_list = [s.strip() for s in symbols.split(',')]
            
            if analysis_type == "comprehensive":
                # 使用ADK集成智能体进行综合分析
                result = await self._run_comprehensive_analysis(symbol_list)
                return self._format_adk_report(result)
            
            elif analysis_type == "technical":
                # 技术分析
                result = await self._run_technical_analysis(symbol_list)
                return self._format_technical_report(result)
            
            elif analysis_type == "critical_thinking":
                # 循环博弈分析
                result = await self._run_critical_thinking(symbol_list)
                return self._format_critical_thinking_report(result)
            
            else:
                return f"❌ 不支持的分析类型: {analysis_type}"
        
        except Exception as e:
            return f"❌ ADK投资组合分析失败: {str(e)}"
    
    async def _run_comprehensive_analysis(self, symbols: List[str]) -> Dict[str, Any]:
        """运行综合分析"""
        return await self.adk_agent.comprehensive_portfolio_analysis(symbols)
    
    async def _run_technical_analysis(self, symbols: List[str]) -> Dict[str, Any]:
        """运行技术分析"""
        # 获取市场数据
        market_data = {}
        for symbol in symbols:
            result = await self.adk_agent.get_stock_hist_adk_style(symbol)
            market_data[symbol] = result
        
        # 技术分析
        technical_analysis = await self.adk_agent.technical_analysis_adk_style(symbols)
        
        return {
            'market_data': market_data,
            'technical_analysis': technical_analysis
        }
    
    async def _run_critical_thinking(self, symbols: List[str]) -> Dict[str, Any]:
        """运行循环博弈分析"""
        portfolio_data = {
            'symbols': symbols,
            'timestamp': datetime.now().isoformat()
        }
        
        return await self.adk_agent.critical_thinking_loop(portfolio_data, max_iterations=5)
    
    def _format_adk_report(self, result: Dict[str, Any]) -> str:
        """格式化ADK风格的综合报告"""
        return f"""
# 🚀 ADK风格投资组合深度分析报告

## 📊 分析概览
- **分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **分析框架**: Google ADK + NeMo Agent Toolkit
- **智能体协作**: 多智能体并行 + 循环博弈

## 📈 技术分析结果
{self._format_technical_section(result.get('technical_analysis', {}))}

## 🧠 循环博弈分析
{self._format_critical_thinking_section(result.get('critical_thinking', {}))}

## 🎯 最终投资建议
{self._format_final_recommendations(result.get('critical_thinking', {}).get('final_conclusion', {}))}

---
*本报告基于Google ADK架构和NeMo Agent Toolkit生成，采用多智能体协作和循环博弈分析*
        """
    
    def _format_technical_section(self, technical_data: Dict[str, Any]) -> str:
        """格式化技术分析部分"""
        if not technical_data:
            return "技术分析数据不可用"
        
        portfolio_analysis = technical_data.get('portfolio_analysis', {})
        individual_analysis = technical_data.get('individual_analysis', {})
        
        return f"""
### 📊 投资组合指标
- **Beta**: {portfolio_analysis.get('beta', 'N/A')}
- **Alpha**: {portfolio_analysis.get('alpha', 'N/A')}
- **Sharpe Ratio**: {portfolio_analysis.get('sharpe_ratio', 'N/A')}
- **波动率**: {portfolio_analysis.get('volatility', 'N/A')}
- **风险评估**: {portfolio_analysis.get('risk_assessment', 'N/A')}

### 📈 个股技术分析
{self._format_individual_analysis(individual_analysis)}
        """
    
    def _format_individual_analysis(self, individual_data: Dict[str, Any]) -> str:
        """格式化个股分析"""
        if not individual_data:
            return "个股分析数据不可用"
        
        analysis_text = ""
        for symbol, data in individual_data.items():
            analysis_text += f"""
**{symbol}**:
- 趋势强度: {data.get('trend_strength', 'N/A')}
- 支撑位: {', '.join(data.get('support_levels', []))}
- 阻力位: {', '.join(data.get('resistance_levels', []))}
- 止损位: {data.get('stop_loss', 'N/A')}
- 展望: {data.get('outlook', 'N/A')}
"""
        
        return analysis_text
    
    def _format_critical_thinking_section(self, critical_data: Dict[str, Any]) -> str:
        """格式化循环博弈分析部分"""
        if not critical_data:
            return "循环博弈分析数据不可用"
        
        debate_history = critical_data.get('debate_history', [])
        iterations = critical_data.get('iterations', 0)
        
        return f"""
### 🧠 多轮辩论分析 ({iterations}轮)

**辩论过程**:
{self._format_debate_history(debate_history)}

**最终结论**:
{self._format_final_conclusion(critical_data.get('final_conclusion', {}))}
        """
    
    def _format_debate_history(self, debate_history: List[Dict[str, Any]]) -> str:
        """格式化辩论历史"""
        if not debate_history:
            return "辩论历史不可用"
        
        history_text = ""
        current_iteration = 0
        
        for entry in debate_history:
            if entry.get('iteration', 0) != current_iteration:
                current_iteration = entry.get('iteration', 0)
                history_text += f"\n**第{current_iteration}轮辩论**:\n"
            
            agent_type = "🚀 激进型" if entry.get('agent') == 'risk_aggressive' else "🛡️ 保守型"
            history_text += f"- {agent_type}: {entry.get('response', '')[:100]}...\n"
        
        return history_text
    
    def _format_final_conclusion(self, conclusion: Dict[str, Any]) -> str:
        """格式化最终结论"""
        if not conclusion:
            return "最终结论不可用"
        
        return f"""
- **投资建议**: {conclusion.get('final_recommendation', 'N/A')}
- **风险等级**: {conclusion.get('risk_level', 'N/A')}
- **置信度**: {conclusion.get('confidence_level', 'N/A')}
- **关键洞察**: {', '.join(conclusion.get('key_insights', []))}
- **行动计划**: {', '.join(conclusion.get('action_plan', []))}
        """
    
    def _format_final_recommendations(self, conclusion: Dict[str, Any]) -> str:
        """格式化最终投资建议"""
        if not conclusion:
            return "投资建议不可用"
        
        return f"""
## 🎯 投资策略建议

**核心建议**: {conclusion.get('final_recommendation', '平衡配置')}
**风险控制**: {conclusion.get('risk_level', '中等风险')}
**执行计划**: 
{chr(10).join([f"- {action}" for action in conclusion.get('action_plan', [])])}

**重要提醒**: 投资有风险，建议根据个人风险承受能力调整策略
        """
    
    def _format_technical_report(self, result: Dict[str, Any]) -> str:
        """格式化技术分析报告"""
        return f"""
# 📈 ADK风格技术分析报告

## 📊 市场数据概览
{self._format_market_data_section(result.get('market_data', {}))}

## 📈 技术分析结果
{self._format_technical_section(result.get('technical_analysis', {}))}

---
*基于ADK架构的专业技术分析*
        """
    
    def _format_market_data_section(self, market_data: Dict[str, Any]) -> str:
        """格式化市场数据部分"""
        if not market_data:
            return "市场数据不可用"
        
        data_text = ""
        for symbol, data in market_data.items():
            status = data.get('status', 'unknown')
            filename = data.get('filename', 'N/A')
            data_text += f"- **{symbol}**: {status} - {filename}\n"
        
        return data_text
    
    def _format_critical_thinking_report(self, result: Dict[str, Any]) -> str:
        """格式化循环博弈分析报告"""
        return f"""
# 🧠 ADK风格循环博弈分析报告

## 🎯 分析框架
- **智能体类型**: 风险激进型 vs 风险保守型
- **辩论轮数**: {result.get('iterations', 0)}轮
- **分析时间**: {result.get('timestamp', 'N/A')}

## 🧠 循环博弈过程
{self._format_critical_thinking_section(result)}

---
*基于ADK架构的多智能体循环博弈分析*
        """


# NeMo Agent Toolkit工具函数
async def adk_portfolio_analysis_tool(symbols: str, analysis_type: str = "comprehensive") -> str:
    """
    ADK风格投资组合分析工具
    为NeMo Agent Toolkit提供专业的多智能体分析功能
    """
    try:
        tools = ADKNemoTools()
        return await tools.adk_portfolio_analysis(symbols, analysis_type)
    except Exception as e:
        return f"❌ ADK分析工具执行失败: {str(e)}"


def adk_technical_analysis_tool(symbols: str) -> str:
    """
    ADK风格技术分析工具
    """
    return adk_portfolio_analysis_tool(symbols, "technical")


def adk_critical_thinking_tool(symbols: str) -> str:
    """
    ADK风格循环博弈分析工具
    """
    return adk_portfolio_analysis_tool(symbols, "critical_thinking")


# 工具注册字典
ADK_NEMO_TOOLS = {
    "adk_portfolio_analysis": adk_portfolio_analysis_tool,
    "adk_technical_analysis": adk_technical_analysis_tool,
    "adk_critical_thinking": adk_critical_thinking_tool,
}


def get_adk_tool_function(tool_name: str):
    """获取ADK工具函数"""
    return ADK_NEMO_TOOLS.get(tool_name)


if __name__ == "__main__":
    # 测试ADK集成工具
    print("=== ADK风格NeMo集成工具测试 ===")
    
    # 测试综合分析
    print("\n🚀 测试ADK风格综合分析:")
    result = adk_portfolio_analysis_tool("688256,AAPL,TSLA,01810", "comprehensive")
    print(result[:500] + "..." if len(result) > 500 else result)
    
    # 测试技术分析
    print("\n📈 测试ADK风格技术分析:")
    result = adk_technical_analysis_tool("688256,AAPL")
    print(result[:300] + "..." if len(result) > 300 else result)
    
    # 测试循环博弈
    print("\n🧠 测试ADK风格循环博弈:")
    result = adk_critical_thinking_tool("688256,AAPL")
    print(result[:300] + "..." if len(result) > 300 else result)
    
    print("\n✅ ADK集成工具测试完成")
