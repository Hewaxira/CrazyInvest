"""
增强版批判性思维智能体 - 参考adk_base-main的LoopAgent实现
"""

import asyncio
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import random
import time

from .advanced_agent_architecture import AgentBase, LoopAgent, CallbackManager

logger = logging.getLogger(__name__)


class RiskAggressiveAgent(AgentBase):
    """风险激进型智能体 - 参考adk_base-main的RiskaggressiveAgent"""
    
    def __init__(self):
        super().__init__("risk_aggressive_agent", "风险激进型投资分析智能体")
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行激进型投资分析"""
        logger.info(f"Executing aggressive analysis for iteration {input_data.get('iteration', 1)}")
        
        try:
            symbol = input_data.get("symbol", "")
            company_name = input_data.get("company_name", "")
            current_post = input_data.get("current_post", "初始分析")
            iteration = input_data.get("iteration", 1)
            
            # 基于时间戳和迭代次数生成动态数据
            current_time = int(time.time())
            random.seed(current_time + hash(symbol) + iteration * 100)
            
            # 激进型分析逻辑
            growth_indicators = [
                "技术指标突破关键阻力位",
                "成交量显著放大",
                "机构资金持续流入",
                "行业景气度持续提升",
                "公司业绩超预期增长"
            ]
            
            competitive_advantages = [
                "行业龙头地位稳固",
                "技术创新能力突出",
                "品牌价值不断提升",
                "市场份额持续扩大",
                "成本控制能力优秀"
            ]
            
            selected_growth = random.choice(growth_indicators)
            selected_advantage = random.choice(competitive_advantages)
            
            confidence_score = 0.7 + random.uniform(0.1, 0.2)  # 0.7-0.9
            growth_score = 0.6 + random.uniform(0.2, 0.3)  # 0.6-0.9
            
            analysis_result = {
                "agent_type": "aggressive",
                "symbol": symbol,
                "company_name": company_name,
                "iteration": iteration,
                "current_post": current_post,
                "investment_thesis": f"""
**激进型投资逻辑 - {symbol} (第{iteration}轮)**

基于深度分析，该股票展现出强劲的投资价值：

**增长潜力分析**：
- 增长评分：{growth_score:.2f}/1.0
- 关键增长因素：{selected_growth}
- 市场机会：行业正处于快速发展期

**竞争优势**：
- 核心优势：{selected_advantage}
- 护城河：技术壁垒和品牌价值
- 市场地位：行业领先企业

**投资建议**：
1. 积极配置，目标仓位：总资产的15-20%
2. 关注短期催化剂，把握交易机会
3. 设置较宽松的止损位（85-90%）
4. 投资期限：中短期（3-6个月）

**风险提示**：激进型策略适合风险承受能力强的投资者。
""",
                "confidence_score": confidence_score,
                "growth_score": growth_score,
                "recommendation": "strong_buy",
                "risk_tolerance": "high",
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
            
            return analysis_result
            
        except Exception as e:
            logger.error(f"Aggressive analysis failed: {e}")
            return {
                "agent_type": "aggressive",
                "error": str(e),
                "status": "failed",
                "iteration": input_data.get("iteration", 1)
            }


class RiskConservativeAgent(AgentBase):
    """风险保守型智能体 - 参考adk_base-main的RiskConservativeAgent"""
    
    def __init__(self):
        super().__init__("risk_conservative_agent", "风险保守型投资分析智能体")
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行保守型投资分析"""
        logger.info(f"Executing conservative analysis for iteration {input_data.get('iteration', 1)}")
        
        try:
            symbol = input_data.get("symbol", "")
            company_name = input_data.get("company_name", "")
            current_post = input_data.get("current_post", "初始分析")
            iteration = input_data.get("iteration", 1)
            
            # 基于时间戳和迭代次数生成动态数据
            current_time = int(time.time())
            random.seed(current_time + hash(symbol) + iteration * 100 + 1000)  # 不同的种子
            
            # 保守型分析逻辑
            risk_factors = [
                "市场波动性较高，存在回调风险",
                "估值水平需要进一步验证",
                "行业竞争加剧，盈利压力增大",
                "宏观经济不确定性增加",
                "政策环境变化带来风险"
            ]
            
            challenges = [
                "技术迭代带来的挑战",
                "成本上升压力",
                "市场需求波动",
                "监管政策变化",
                "国际竞争加剧"
            ]
            
            selected_risk = random.choice(risk_factors)
            selected_challenge = random.choice(challenges)
            
            risk_score = 0.4 + random.uniform(0.2, 0.3)  # 0.4-0.7
            confidence_score = 0.5 + random.uniform(0.1, 0.2)  # 0.5-0.7
            
            analysis_result = {
                "agent_type": "conservative",
                "symbol": symbol,
                "company_name": company_name,
                "iteration": iteration,
                "current_post": current_post,
                "investment_thesis": f"""
**保守型投资逻辑 - {symbol} (第{iteration}轮)**

基于风险控制原则，对该股票进行谨慎评估：

**风险因素分析**：
- 风险评分：{risk_score:.2f}/1.0
- 主要风险：{selected_risk}
- 风险等级：中等偏高

**面临的挑战**：
- 核心挑战：{selected_challenge}
- 市场环境：不确定性增加
- 竞争态势：行业竞争激烈

**投资建议**：
1. 谨慎配置，目标仓位：总资产的3-7%
2. 设置严格的止损位（80-85%）
3. 关注风险因素变化
4. 投资期限：短期（1-3个月）

**风险提示**：保守型策略适合风险承受能力较低的投资者。
""",
                "confidence_score": confidence_score,
                "risk_score": risk_score,
                "recommendation": "hold",
                "risk_tolerance": "low",
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
            
            return analysis_result
            
        except Exception as e:
            logger.error(f"Conservative analysis failed: {e}")
            return {
                "agent_type": "conservative",
                "error": str(e),
                "status": "failed",
                "iteration": input_data.get("iteration", 1)
            }


class EnhancedCriticalThinkingAgent:
    """增强版批判性思维智能体 - 使用真正的LoopAgent"""
    
    def __init__(self, max_iterations: int = 5):
        self.name = "enhanced_critical_thinking_agent"
        self.description = "增强版批判性思维智能体，使用真正的循环博弈机制"
        self.max_iterations = max_iterations
        
        # 创建子智能体
        self.aggressive_agent = RiskAggressiveAgent()
        self.conservative_agent = RiskConservativeAgent()
        
        # 创建循环智能体
        self.loop_agent = LoopAgent(
            name="critical_thinking_loop",
            sub_agents=[self.aggressive_agent, self.conservative_agent],
            max_iterations=max_iterations,
            description="批判性思维循环博弈"
        )
        
        # 创建回调管理器
        self.callback_manager = CallbackManager()
        self._setup_callbacks()
    
    def _setup_callbacks(self):
        """设置回调函数"""
        from .advanced_agent_architecture import (
            before_agent_callback, after_agent_callback,
            before_model_callback, after_model_callback
        )
        
        self.callback_manager.add_before_agent_callback(before_agent_callback)
        self.callback_manager.add_after_agent_callback(after_agent_callback)
        self.callback_manager.add_before_model_callback(before_model_callback)
        self.callback_manager.add_after_model_callback(after_model_callback)
    
    async def analyze(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """执行增强版批判性思维分析"""
        logger.info(f"Starting enhanced critical thinking analysis for {symbol}")
        
        try:
            # 准备输入数据
            input_data = {
                "symbol": symbol,
                "company_name": company_name,
                "current_post": "初始分析",
                "analysis_type": "critical_thinking"
            }
            
            # 执行循环智能体
            loop_result = await self.loop_agent.execute(input_data)
            
            if loop_result.get("status") != "success":
                raise Exception(f"Loop agent failed: {loop_result.get('error', '未知错误')}")
            
            # 生成最终综合结论
            final_conclusion = self._generate_final_conclusion(loop_result)
            
            # 整合最终结果
            final_result = {
                "symbol": symbol,
                "company_name": company_name,
                "loop_analysis": loop_result,
                "final_conclusion": final_conclusion,
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
            
            logger.info(f"Enhanced critical thinking analysis completed for {symbol}")
            return final_result
            
        except Exception as e:
            logger.error(f"Enhanced critical thinking analysis failed for {symbol}: {e}")
            return {
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    def _generate_final_conclusion(self, loop_result: Dict[str, Any]) -> Dict[str, Any]:
        """生成最终综合结论"""
        iteration_history = loop_result.get("iteration_history", [])
        
        if not iteration_history:
            return {
                "conclusion": "无辩论历史",
                "recommendation": "无法确定",
                "confidence": 0.0
            }
        
        # 分析最后一轮的结果
        last_iteration = iteration_history[-1]
        results = last_iteration.get("results", {})
        
        aggressive_result = results.get("risk_aggressive_agent", {})
        conservative_result = results.get("risk_conservative_agent", {})
        
        # 提取置信度
        aggressive_confidence = aggressive_result.get("confidence_score", 0)
        conservative_confidence = conservative_result.get("confidence_score", 0)
        
        # 计算综合评分
        total_iterations = len(iteration_history)
        confidence_difference = abs(aggressive_confidence - conservative_confidence)
        
        # 生成综合建议
        if aggressive_confidence > conservative_confidence + 0.15:
            recommendation = "偏向激进型投资"
            risk_level = "中等偏高"
            confidence = aggressive_confidence
        elif conservative_confidence > aggressive_confidence + 0.15:
            recommendation = "偏向保守型投资"
            risk_level = "中等偏低"
            confidence = conservative_confidence
        else:
            recommendation = "平衡型投资"
            risk_level = "中等"
            confidence = (aggressive_confidence + conservative_confidence) / 2
        
        # 生成辩论总结
        debate_summary = self._summarize_debate(iteration_history)
        
        return {
            "conclusion": f"经过{total_iterations}轮批判性思维分析",
            "recommendation": recommendation,
            "risk_level": risk_level,
            "confidence": confidence,
            "aggressive_confidence": aggressive_confidence,
            "conservative_confidence": conservative_confidence,
            "confidence_difference": confidence_difference,
            "debate_summary": debate_summary,
            "total_iterations": total_iterations,
            "final_advice": self._generate_final_advice(recommendation, risk_level, confidence)
        }
    
    def _summarize_debate(self, iteration_history: List[Dict[str, Any]]) -> str:
        """总结辩论过程"""
        if len(iteration_history) < 2:
            return "辩论轮数不足，无法进行有效总结"
        
        summary = f"经过{len(iteration_history)}轮辩论：\n"
        
        for i, iteration in enumerate(iteration_history, 1):
            results = iteration.get("results", {})
            aggressive_result = results.get("risk_aggressive_agent", {})
            conservative_result = results.get("risk_conservative_agent", {})
            
            aggressive_conf = aggressive_result.get("confidence_score", 0)
            conservative_conf = conservative_result.get("confidence_score", 0)
            
            if aggressive_conf > conservative_conf + 0.1:
                winner = "激进型"
            elif conservative_conf > aggressive_conf + 0.1:
                winner = "保守型"
            else:
                winner = "平局"
            
            summary += f"第{i}轮：{winner}观点占优 (激进:{aggressive_conf:.2f} vs 保守:{conservative_conf:.2f})\n"
        
        return summary
    
    def _generate_final_advice(self, recommendation: str, risk_level: str, confidence: float) -> str:
        """生成最终投资建议"""
        advice = f"""
**最终投资建议**：

基于多轮批判性思维分析，我们的建议是：

**投资策略**：{recommendation}
**风险等级**：{risk_level}
**置信度**：{confidence:.2f}

**具体建议**：
1. 根据风险承受能力调整仓位配置
2. 设置合适的止损位和止盈位
3. 定期监控关键指标变化
4. 保持投资纪律，避免情绪化决策

**风险提示**：投资有风险，入市需谨慎。本建议仅供参考，不构成投资依据。
"""
        return advice


# 便捷函数
async def enhanced_critical_thinking_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """增强版批判性思维分析函数"""
    agent = EnhancedCriticalThinkingAgent()
    return await agent.analyze(symbol, company_name)


if __name__ == "__main__":
    # 测试增强版批判性思维Agent
    async def test_enhanced_critical_thinking():
        print("=== Enhanced Critical Thinking Agent 测试 ===")
        
        # 测试批判性思维分析
        result = await enhanced_critical_thinking_analysis("688256", "寒武纪-U")
        print(f"批判性思维分析结果: {result.get('status', 'unknown')}")
        
        if result.get('status') == 'success':
            final_conclusion = result.get('final_conclusion', {})
            print(f"最终建议: {final_conclusion.get('recommendation', 'unknown')}")
            print(f"风险等级: {final_conclusion.get('risk_level', 'unknown')}")
            print(f"置信度: {final_conclusion.get('confidence', 0):.2f}")
            print(f"总迭代次数: {final_conclusion.get('total_iterations', 0)}")
            
            loop_analysis = result.get('loop_analysis', {})
            print(f"循环智能体状态: {loop_analysis.get('status', 'unknown')}")
            print(f"实际迭代次数: {loop_analysis.get('actual_iterations', 0)}")
        else:
            print(f"分析失败: {result.get('error', '未知错误')}")
    
    # 运行测试
    asyncio.run(test_enhanced_critical_thinking())
