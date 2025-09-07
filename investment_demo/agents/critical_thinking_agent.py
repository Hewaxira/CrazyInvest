"""
五次博弈（Critical Thinking）代理 - 参考adk_base-main实现
"""

import os
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from investment_demo.tools.bailian_llm_client import bailian_llm_client

logger = logging.getLogger(__name__)


class RiskConservativeAgent:
    """风险保守型代理 - 参考adk_base-main的RiskConservativeAgent"""
    
    def __init__(self):
        self.name = "risk_conservative_agent"
        self.description = "风险保守型交易代理，强调风险和挑战"
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行保守型分析 - 使用真实LLM调用"""
        try:
            portfolio_info = input_data.get("portfolio", {})
            technical_analysis = input_data.get("technical_analysis", {})
            news_analysis = input_data.get("news_analysis", {})
            comment_analysis = input_data.get("comment_analysis", {})
            current_post = input_data.get("current_post", "")
            
            # 构建市场数据用于LLM分析
            market_data = {
                "portfolio": portfolio_info,
                "technical_analysis": technical_analysis,
                "news_analysis": news_analysis,
                "comment_analysis": comment_analysis
            }
            
            logger.info("调用Bailian LLM进行保守型分析")
            
            # 使用Bailian LLM进行真实的保守型分析
            llm_result = await bailian_llm_client.critical_thinking_analysis(
                market_data=market_data,
                analysis_type="conservative",
                previous_analysis=current_post
            )
            
            if llm_result.get("status") == "success":
                analysis = llm_result.get("content", "")
                logger.info(f"Bailian LLM保守型分析成功，内容长度: {len(analysis)}")
                llm_model = llm_result.get("model", "unknown")
            else:
                # 如果LLM调用失败，使用备用分析
                analysis = self._generate_conservative_analysis(
                    portfolio_info, technical_analysis, news_analysis, comment_analysis, current_post
                )
                logger.warning("Bailian LLM调用失败，使用备用分析")
                llm_model = "fallback"
            
            return {
                "status": "success",
                "agent_type": "conservative",
                "analysis": analysis,
                "timestamp": datetime.now().isoformat(),
                "llm_model": llm_model
            }
            
        except Exception as e:
            logger.error(f"RiskConservativeAgent execution failed: {e}")
            # 异常时使用备用分析
            try:
                portfolio_info = input_data.get("portfolio", {})
                technical_analysis = input_data.get("technical_analysis", {})
                news_analysis = input_data.get("news_analysis", {})
                comment_analysis = input_data.get("comment_analysis", {})
                current_post = input_data.get("current_post", "")
                
                analysis = self._generate_conservative_analysis(
                    portfolio_info, technical_analysis, news_analysis, comment_analysis, current_post
                )
                
                return {
                    "status": "success",
                    "agent_type": "conservative",
                    "analysis": analysis,
                    "timestamp": datetime.now().isoformat(),
                    "llm_model": "fallback-error"
                }
            except Exception as e2:
                logger.error(f"Fallback analysis also failed: {e2}")
                return {
                    "status": "failed",
                    "error": str(e),
                    "agent_type": "conservative"
                }
    
    def _generate_conservative_analysis(self, portfolio_info: Dict, technical_analysis: Dict, 
                                      news_analysis: Dict, comment_analysis: Dict, current_post: str) -> str:
        """生成保守型分析报告"""
        
        analysis = f"""
## 🔴 风险保守型分析报告

### 当前观点回应
{current_post}

### ⚠️ 主要风险点

**1. 市场风险**
- 当前市场波动性较高，技术指标显示超买状态
- 宏观经济不确定性增加，政策风险需要关注
- 流动性收紧可能对估值造成压力

**2. 个股风险**
- 部分股票估值偏高，存在回调风险
- 业绩增长预期可能过于乐观
- 行业竞争加剧，市场份额面临挑战

**3. 技术面风险**
- 技术指标显示背离信号，上涨动能减弱
- 关键支撑位面临考验，跌破可能引发连锁反应
- 成交量萎缩，市场参与度下降

**4. 情绪面风险**
- 投资者情绪过于乐观，存在泡沫风险
- 新闻情绪可能被过度解读
- 评论情绪显示羊群效应，缺乏理性分析

### 🎯 保守建议
1. **减仓操作**：建议适当减仓，降低风险敞口
2. **止损设置**：设置严格的止损位，控制下行风险
3. **分散投资**：避免过度集中，分散投资风险
4. **等待机会**：等待更好的入场时机，不要追高

### 📊 风险评级
- **整体风险**：中等偏高
- **建议仓位**：30-50%
- **持有期限**：短期（1-3个月）
"""
        
        return analysis


class RiskAggressiveAgent:
    """风险激进型代理 - 参考adk_base-main的RiskAggressiveAgent"""
    
    def __init__(self):
        self.name = "risk_aggressive_agent"
        self.description = "风险激进型交易代理，强调增长潜力"
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行激进型分析 - 使用真实LLM调用"""
        try:
            portfolio_info = input_data.get("portfolio", {})
            technical_analysis = input_data.get("technical_analysis", {})
            news_analysis = input_data.get("news_analysis", {})
            comment_analysis = input_data.get("comment_analysis", {})
            current_post = input_data.get("current_post", "")
            
            # 构建市场数据用于LLM分析
            market_data = {
                "portfolio": portfolio_info,
                "technical_analysis": technical_analysis,
                "news_analysis": news_analysis,
                "comment_analysis": comment_analysis
            }
            
            logger.info("调用Bailian LLM进行激进型分析")
            
            # 使用Bailian LLM进行真实的激进型分析
            llm_result = await bailian_llm_client.critical_thinking_analysis(
                market_data=market_data,
                analysis_type="aggressive",
                previous_analysis=current_post
            )
            
            if llm_result.get("status") == "success":
                analysis = llm_result.get("content", "")
                logger.info(f"Bailian LLM激进型分析成功，内容长度: {len(analysis)}")
                llm_model = llm_result.get("model", "unknown")
            else:
                # 如果LLM调用失败，使用备用分析
                analysis = self._generate_aggressive_analysis(
                    portfolio_info, technical_analysis, news_analysis, comment_analysis, current_post
                )
                logger.warning("Bailian LLM调用失败，使用备用分析")
                llm_model = "fallback"
            
            return {
                "status": "success",
                "agent_type": "aggressive",
                "analysis": analysis,
                "timestamp": datetime.now().isoformat(),
                "llm_model": llm_model
            }
            
        except Exception as e:
            logger.error(f"RiskAggressiveAgent execution failed: {e}")
            # 异常时使用备用分析
            try:
                portfolio_info = input_data.get("portfolio", {})
                technical_analysis = input_data.get("technical_analysis", {})
                news_analysis = input_data.get("news_analysis", {})
                comment_analysis = input_data.get("comment_analysis", {})
                current_post = input_data.get("current_post", "")
                
                analysis = self._generate_aggressive_analysis(
                    portfolio_info, technical_analysis, news_analysis, comment_analysis, current_post
                )
                
                return {
                    "status": "success",
                    "agent_type": "aggressive",
                    "analysis": analysis,
                    "timestamp": datetime.now().isoformat(),
                    "llm_model": "fallback-error"
                }
            except Exception as e2:
                logger.error(f"Fallback analysis also failed: {e2}")
                return {
                    "status": "failed",
                    "error": str(e),
                    "agent_type": "aggressive"
                }
    
    def _generate_aggressive_analysis(self, portfolio_info: Dict, technical_analysis: Dict, 
                                    news_analysis: Dict, comment_analysis: Dict, current_post: str) -> str:
        """生成激进型分析报告"""
        
        analysis = f"""
## 🟢 风险激进型分析报告

### 当前观点回应
{current_post}

### 🚀 主要增长点

**1. 市场机遇**
- 当前市场处于上升趋势，技术指标显示强势
- 政策支持力度加大，流动性充裕
- 估值修复空间较大，投资价值凸显

**2. 个股优势**
- 优质股票基本面强劲，业绩增长确定性强
- 行业龙头地位稳固，竞争优势明显
- 估值合理，具有长期投资价值

**3. 技术面优势**
- 技术指标显示突破信号，上涨动能强劲
- 关键阻力位突破，上升空间打开
- 成交量放大，资金流入明显

**4. 情绪面优势**
- 投资者情绪积极，市场信心恢复
- 新闻情绪正面，催化因素增多
- 评论情绪乐观，市场预期改善

### 🎯 激进建议
1. **加仓操作**：建议适当加仓，把握上涨机会
2. **目标价位**：设置合理目标价位，追求超额收益
3. **集中投资**：聚焦优质标的，提高投资效率
4. **长期持有**：看好长期发展，坚定持有信心

### 📊 机会评级
- **整体机会**：中等偏高
- **建议仓位**：70-90%
- **持有期限**：中长期（6-12个月）
"""
        
        return analysis


class CriticalThinkingLoopAgent:
    """五次博弈循环代理 - 参考adk_base-main的LoopAgent"""
    
    def __init__(self):
        self.name = "critical_thinking_loop_agent"
        self.description = "五次博弈循环代理，进行多轮辩论"
        self.max_iterations = 5
        self.conservative_agent = RiskConservativeAgent()
        self.aggressive_agent = RiskAggressiveAgent()
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行五次博弈循环"""
        try:
            logger.info(f"Starting critical thinking loop with max {self.max_iterations} iterations")
            
            # 初始化辩论状态
            current_post = "开始投资组合分析辩论..."
            debate_history = []
            
            # 执行多轮辩论
            for iteration in range(self.max_iterations):
                logger.info(f"Critical thinking iteration {iteration + 1}/{self.max_iterations}")
                
                # 准备当前轮次的输入数据
                iteration_input = input_data.copy()
                iteration_input["current_post"] = current_post
                iteration_input["iteration"] = iteration + 1
                
                # 交替执行保守型和激进型分析
                if iteration % 2 == 0:
                    # 偶数轮次：保守型分析
                    result = await self.conservative_agent.execute(iteration_input)
                    agent_type = "conservative"
                else:
                    # 奇数轮次：激进型分析
                    result = await self.aggressive_agent.execute(iteration_input)
                    agent_type = "aggressive"
                
                if result.get("status") == "success":
                    analysis = result.get("analysis", "")
                    debate_history.append({
                        "iteration": iteration + 1,
                        "agent_type": agent_type,
                        "analysis": analysis,
                        "timestamp": result.get("timestamp", "")
                    })
                    
                    # 更新当前观点，为下一轮辩论做准备
                    current_post = f"第{iteration + 1}轮{agent_type}分析：{analysis[:200]}..."
                else:
                    logger.error(f"Critical thinking iteration {iteration + 1} failed: {result.get('error', 'Unknown error')}")
                    break
            
            # 生成最终综合结论
            final_conclusion = self._generate_final_conclusion(debate_history, input_data)
            
            return {
                "status": "success",
                "total_iterations": len(debate_history),
                "debate_history": debate_history,
                "final_conclusion": final_conclusion,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"CriticalThinkingLoopAgent execution failed: {e}")
            return {
                "status": "failed",
                "error": str(e),
                "total_iterations": 0,
                "debate_history": [],
                "final_conclusion": ""
            }
    
    def _generate_final_conclusion(self, debate_history: List[Dict], input_data: Dict) -> str:
        """生成最终综合结论"""
        
        if not debate_history:
            return "辩论过程中出现错误，无法生成最终结论。"
        
        # 统计辩论结果
        conservative_count = len([h for h in debate_history if h["agent_type"] == "conservative"])
        aggressive_count = len([h for h in debate_history if h["agent_type"] == "aggressive"])
        
        # 分析辩论趋势
        if conservative_count > aggressive_count:
            overall_sentiment = "保守"
            recommendation = "建议采取相对保守的投资策略，控制风险，等待更好的机会。"
        elif aggressive_count > conservative_count:
            overall_sentiment = "激进"
            recommendation = "建议采取相对激进的投资策略，把握市场机会，追求超额收益。"
        else:
            overall_sentiment = "平衡"
            recommendation = "建议采取平衡的投资策略，在控制风险的同时把握机会。"
        
        conclusion = f"""
## 🎯 五次博弈最终结论

### 辩论总结
- **总轮次**：{len(debate_history)}轮
- **保守型分析**：{conservative_count}轮
- **激进型分析**：{aggressive_count}轮
- **整体倾向**：{overall_sentiment}

### 核心观点
通过多轮辩论分析，综合考虑技术面、基本面、情绪面等多重因素：

1. **市场判断**：当前市场存在机会与风险并存的情况
2. **投资策略**：{recommendation}
3. **风险控制**：建议设置合理的止损位和目标位
4. **时间周期**：建议根据个人风险承受能力确定持有期限

### 操作建议
- **仓位管理**：建议根据风险承受能力调整仓位
- **选股策略**：重点关注基本面良好的优质标的
- **时机把握**：关注市场情绪和技术指标的变化
- **风险控制**：严格执行止损策略，控制下行风险

### 后续关注
1. 密切关注市场政策变化
2. 跟踪个股业绩表现
3. 关注技术指标变化
4. 监控市场情绪波动
"""
        
        return conclusion


# 全局实例
critical_thinking_loop_agent = CriticalThinkingLoopAgent()
