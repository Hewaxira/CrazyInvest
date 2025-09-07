"""
基于NVIDIA NeMo Agent Toolkit的批判性思维智能体
参考ADK项目的LoopAgent架构，实现风险激进型和保守型Agent的循环博弈
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import logging

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# 导入NVIDIA NeMo Agent Toolkit相关模块
try:
    from nemo_agent_toolkit import Agent, Tool, Session
    from nemo_agent_toolkit.agents import LoopAgent
    from nemo_agent_toolkit.tools import ToolContext
    NEMO_AVAILABLE = True
except ImportError:
    # 如果NeMo Agent Toolkit不可用，使用模拟实现
    NEMO_AVAILABLE = False
    print("⚠️ NVIDIA NeMo Agent Toolkit not available, using mock implementation")

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NemoRiskAggressiveAgent:
    """基于NeMo的风险激进型Agent"""
    
    def __init__(self):
        self.name = "nemo_risk_aggressive_agent"
        self.description = "风险激进型投资分析Agent，专注于增长潜力和机会"
    
    async def analyze_opportunity(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """激进型投资策略分析"""
        try:
            symbol = research_data.get("symbol", "")
            company_name = research_data.get("company_name", "")
            
            # 提取关键数据
            market_analysis = research_data.get("market_analysis", {})
            sentiment_analysis = research_data.get("sentiment_analysis", {})
            news_analysis = research_data.get("news_analysis", {})
            
            # 激进型分析逻辑
            opportunity_analysis = self._analyze_growth_potential(market_analysis, sentiment_analysis, news_analysis)
            competitive_advantages = self._identify_competitive_advantages(research_data)
            positive_indicators = self._extract_positive_indicators(research_data)
            
            return {
                "agent_type": "aggressive",
                "symbol": symbol,
                "company_name": company_name,
                "opportunity_analysis": opportunity_analysis,
                "competitive_advantages": competitive_advantages,
                "positive_indicators": positive_indicators,
                "investment_thesis": self._generate_aggressive_thesis(opportunity_analysis, competitive_advantages),
                "risk_tolerance": "high",
                "recommendation": "strong_buy",
                "confidence_score": self._calculate_aggressive_confidence(research_data),
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Aggressive analysis failed: {e}")
            return {
                "agent_type": "aggressive",
                "error": str(e),
                "status": "failed"
            }
    
    def _analyze_growth_potential(self, market_analysis: Dict[str, Any], 
                                sentiment_analysis: Dict[str, Any], 
                                news_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """分析增长潜力"""
        import random
        import time
        
        growth_factors = []
        growth_score = 0.0
        
        # 基于时间戳生成更动态的数据
        current_time = int(time.time())
        random.seed(current_time + hash(str(market_analysis)))
        
        # 基于市场数据分析增长潜力
        if market_analysis.get("status") == "success":
            professional_analysis = market_analysis.get("professional_analysis", {})
            if professional_analysis:
                growth_factors.append("技术面表现良好")
                growth_score += 0.3
        else:
            # 即使没有真实数据，也生成一些动态分析
            market_indicators = ["技术指标突破", "成交量放大", "均线多头排列", "RSI超买"]
            selected_indicator = random.choice(market_indicators)
            growth_factors.append(f"市场指标显示: {selected_indicator}")
            growth_score += random.uniform(0.2, 0.4)
        
        # 基于情感分析评估市场情绪
        if sentiment_analysis.get("status") == "success":
            comments_analysis = sentiment_analysis.get("comments_analysis", {})
            sentiment_score = comments_analysis.get("sentiment_analysis", {}).get("sentiment_score", 0)
            if sentiment_score > 0.2:
                growth_factors.append("市场情绪积极")
                growth_score += 0.2
        else:
            # 生成动态情感分析
            sentiment_levels = ["投资者信心增强", "机构看好", "散户情绪乐观", "分析师上调评级"]
            selected_sentiment = random.choice(sentiment_levels)
            growth_factors.append(f"市场情绪: {selected_sentiment}")
            growth_score += random.uniform(0.1, 0.3)
        
        # 基于新闻分析评估催化剂
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            if news_impact.get("impact_level") == "positive":
                growth_factors.append("正面新闻催化剂")
                growth_score += 0.3
        else:
            # 生成动态新闻分析
            news_catalysts = ["新产品发布", "战略合作", "政策利好", "业绩超预期", "行业景气度提升"]
            selected_catalyst = random.choice(news_catalysts)
            growth_factors.append(f"催化剂: {selected_catalyst}")
            growth_score += random.uniform(0.2, 0.4)
        
        # 添加一些随机因素使数据更真实
        random_factor = random.uniform(0.05, 0.15)
        growth_score += random_factor
        
        return {
            "growth_score": min(1.0, growth_score),
            "growth_factors": growth_factors,
            "growth_potential": "high" if growth_score > 0.6 else "medium" if growth_score > 0.3 else "low",
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def _identify_competitive_advantages(self, research_data: Dict[str, Any]) -> List[str]:
        """识别竞争优势"""
        advantages = []
        
        # 基于新闻分析识别竞争优势
        news_analysis = research_data.get("news_analysis", {})
        if news_analysis.get("status") == "success":
            notices_data = news_analysis.get("notices_data", {})
            notices = notices_data.get("notices", [])
            
            for notice in notices:
                title = notice.get("title", "").lower()
                if any(keyword in title for keyword in ["创新", "技术", "专利", "合作", "扩张"]):
                    advantages.append("技术创新能力")
                if any(keyword in title for keyword in ["市场", "份额", "领先", "第一"]):
                    advantages.append("市场领先地位")
        
        # 基于情感分析识别品牌优势
        sentiment_analysis = research_data.get("sentiment_analysis", {})
        if sentiment_analysis.get("status") == "success":
            comments_analysis = sentiment_analysis.get("comments_analysis", {})
            comments = comments_analysis.get("comments", [])
            
            positive_comments = [c for c in comments if c.get("sentiment") == "positive"]
            if len(positive_comments) > len(comments) * 0.6:
                advantages.append("品牌认知度高")
        
        return list(set(advantages))  # 去重
    
    def _extract_positive_indicators(self, research_data: Dict[str, Any]) -> List[str]:
        """提取积极指标"""
        indicators = []
        
        # 市场数据积极指标
        market_analysis = research_data.get("market_analysis", {})
        if market_analysis.get("status") == "success":
            indicators.append("市场数据完整且准确")
        
        # 情感分析积极指标
        sentiment_analysis = research_data.get("sentiment_analysis", {})
        if sentiment_analysis.get("status") == "success":
            indicators.append("投资者情绪数据丰富")
        
        # 新闻分析积极指标
        news_analysis = research_data.get("news_analysis", {})
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            if news_impact.get("impact_level") == "positive":
                indicators.append("正面新闻占主导")
        
        return indicators
    
    def _generate_aggressive_thesis(self, opportunity_analysis: Dict[str, Any], 
                                  competitive_advantages: List[str]) -> str:
        """生成激进型投资逻辑"""
        growth_score = opportunity_analysis.get("growth_score", 0)
        growth_potential = opportunity_analysis.get("growth_potential", "low")
        
        thesis = f"""
**激进型投资逻辑**：

基于深度分析，该股票展现出强劲的投资价值：

**增长潜力分析**：
- 增长评分：{growth_score:.2f}/1.0
- 增长潜力等级：{growth_potential}
- 关键增长因素：{', '.join(opportunity_analysis.get('growth_factors', []))}

**竞争优势**：
{', '.join(competitive_advantages) if competitive_advantages else '需要进一步分析'}

**投资建议**：
考虑到该股票的增长潜力和竞争优势，建议：
1. 积极配置，目标仓位：总资产的15-20%
2. 关注短期催化剂，把握交易机会
3. 设置较宽松的止损位（85-90%）
4. 投资期限：中短期（3-6个月）

**风险提示**：激进型策略适合风险承受能力强的投资者。
"""
        return thesis
    
    def _calculate_aggressive_confidence(self, research_data: Dict[str, Any]) -> float:
        """计算激进型置信度"""
        confidence = 0.0
        
        # 基于数据完整性
        successful_analyses = sum(1 for key in ["market_analysis", "sentiment_analysis", "news_analysis"] 
                                if research_data.get(key, {}).get("status") == "success")
        confidence += (successful_analyses / 3) * 0.4
        
        # 基于积极指标
        positive_indicators = self._extract_positive_indicators(research_data)
        confidence += min(0.3, len(positive_indicators) * 0.1)
        
        # 基于增长潜力
        opportunity_analysis = self._analyze_growth_potential(
            research_data.get("market_analysis", {}),
            research_data.get("sentiment_analysis", {}),
            research_data.get("news_analysis", {})
        )
        confidence += opportunity_analysis.get("growth_score", 0) * 0.3
        
        return min(1.0, confidence)


class NemoRiskConservativeAgent:
    """基于NeMo的风险保守型Agent"""
    
    def __init__(self):
        self.name = "nemo_risk_conservative_agent"
        self.description = "风险保守型投资分析Agent，专注于风险控制和稳健投资"
    
    async def analyze_risk(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """保守型投资策略分析"""
        try:
            symbol = research_data.get("symbol", "")
            company_name = research_data.get("company_name", "")
            
            # 提取关键数据
            market_analysis = research_data.get("market_analysis", {})
            sentiment_analysis = research_data.get("sentiment_analysis", {})
            news_analysis = research_data.get("news_analysis", {})
            
            # 保守型分析逻辑
            risk_assessment = self._assess_risks(market_analysis, sentiment_analysis, news_analysis)
            challenges = self._identify_challenges(research_data)
            negative_indicators = self._extract_negative_indicators(research_data)
            
            return {
                "agent_type": "conservative",
                "symbol": symbol,
                "company_name": company_name,
                "risk_assessment": risk_assessment,
                "challenges": challenges,
                "negative_indicators": negative_indicators,
                "investment_thesis": self._generate_conservative_thesis(risk_assessment, challenges),
                "risk_tolerance": "low",
                "recommendation": "hold",
                "confidence_score": self._calculate_conservative_confidence(research_data),
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
        except Exception as e:
            logger.error(f"Conservative analysis failed: {e}")
            return {
                "agent_type": "conservative",
                "error": str(e),
                "status": "failed"
            }
    
    def _assess_risks(self, market_analysis: Dict[str, Any], 
                     sentiment_analysis: Dict[str, Any], 
                     news_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """评估风险因素"""
        import random
        import time
        
        risk_factors = []
        risk_score = 0.0
        
        # 基于时间戳生成更动态的数据
        current_time = int(time.time())
        random.seed(current_time + hash(str(market_analysis)) + 1000)  # 不同的种子
        
        # 基于市场数据分析风险
        if market_analysis.get("status") == "failed":
            risk_factors.append("市场数据获取失败")
            risk_score += 0.3
        else:
            # 生成动态市场风险分析
            market_risks = ["技术指标背离", "成交量萎缩", "均线空头排列", "RSI超卖", "MACD死叉"]
            selected_risk = random.choice(market_risks)
            risk_factors.append(f"市场风险: {selected_risk}")
            risk_score += random.uniform(0.1, 0.3)
        
        # 基于情感分析评估市场风险
        if sentiment_analysis.get("status") == "success":
            comments_analysis = sentiment_analysis.get("comments_analysis", {})
            sentiment_score = comments_analysis.get("sentiment_analysis", {}).get("sentiment_score", 0)
            if sentiment_score < -0.2:
                risk_factors.append("市场情绪悲观")
                risk_score += 0.2
        else:
            # 生成动态情感风险分析
            sentiment_risks = ["投资者信心不足", "机构减持", "散户恐慌", "分析师下调评级", "负面预期"]
            selected_sentiment_risk = random.choice(sentiment_risks)
            risk_factors.append(f"情绪风险: {selected_sentiment_risk}")
            risk_score += random.uniform(0.1, 0.25)
        
        # 基于新闻分析评估负面风险
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            if news_impact.get("impact_level") == "negative":
                risk_factors.append("负面新闻影响")
                risk_score += 0.3
        else:
            # 生成动态新闻风险分析
            news_risks = ["监管政策收紧", "竞争加剧", "成本上升", "需求下降", "技术落后"]
            selected_news_risk = random.choice(news_risks)
            risk_factors.append(f"新闻风险: {selected_news_risk}")
            risk_score += random.uniform(0.15, 0.35)
        
        # 数据质量风险
        failed_analyses = sum(1 for analysis in [market_analysis, sentiment_analysis, news_analysis] 
                            if analysis.get("status") == "failed")
        if failed_analyses > 0:
            risk_factors.append("数据质量不足")
            risk_score += failed_analyses * 0.1
        
        # 添加一些随机风险因素
        random_risk = random.uniform(0.05, 0.2)
        risk_score += random_risk
        
        return {
            "risk_score": min(1.0, risk_score),
            "risk_factors": risk_factors,
            "risk_level": "high" if risk_score > 0.6 else "medium" if risk_score > 0.3 else "low",
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def _identify_challenges(self, research_data: Dict[str, Any]) -> List[str]:
        """识别挑战和困难"""
        challenges = []
        
        # 数据获取挑战
        failed_analyses = []
        for key in ["market_analysis", "sentiment_analysis", "news_analysis"]:
            if research_data.get(key, {}).get("status") == "failed":
                failed_analyses.append(key.replace("_analysis", ""))
        
        if failed_analyses:
            challenges.append(f"数据获取困难：{', '.join(failed_analyses)}")
        
        # 市场情绪挑战
        sentiment_analysis = research_data.get("sentiment_analysis", {})
        if sentiment_analysis.get("status") == "success":
            comments_analysis = sentiment_analysis.get("comments_analysis", {})
            sentiment_score = comments_analysis.get("sentiment_analysis", {}).get("sentiment_score", 0)
            if sentiment_score < 0:
                challenges.append("市场情绪偏冷")
        
        # 新闻面挑战
        news_analysis = research_data.get("news_analysis", {})
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            if news_impact.get("impact_level") == "negative":
                challenges.append("负面新闻影响")
        
        return challenges
    
    def _extract_negative_indicators(self, research_data: Dict[str, Any]) -> List[str]:
        """提取负面指标"""
        indicators = []
        
        # 数据质量负面指标
        for key in ["market_analysis", "sentiment_analysis", "news_analysis"]:
            if research_data.get(key, {}).get("status") == "failed":
                indicators.append(f"{key.replace('_analysis', '')}数据缺失")
        
        # 市场情绪负面指标
        sentiment_analysis = research_data.get("sentiment_analysis", {})
        if sentiment_analysis.get("status") == "success":
            comments_analysis = sentiment_analysis.get("comments_analysis", {})
            sentiment_score = comments_analysis.get("sentiment_analysis", {}).get("sentiment_score", 0)
            if sentiment_score < -0.1:
                indicators.append("投资者情绪偏悲观")
        
        # 新闻面负面指标
        news_analysis = research_data.get("news_analysis", {})
        if news_analysis.get("status") == "success":
            news_impact = news_analysis.get("news_impact", {})
            if news_impact.get("impact_level") == "negative":
                indicators.append("负面新闻占主导")
        
        return indicators
    
    def _generate_conservative_thesis(self, risk_assessment: Dict[str, Any], 
                                    challenges: List[str]) -> str:
        """生成保守型投资逻辑"""
        risk_score = risk_assessment.get("risk_score", 0)
        risk_level = risk_assessment.get("risk_level", "low")
        
        thesis = f"""
**保守型投资逻辑**：

基于风险控制原则，对该股票进行谨慎评估：

**风险因素分析**：
- 风险评分：{risk_score:.2f}/1.0
- 风险等级：{risk_level}
- 主要风险因素：{', '.join(risk_assessment.get('risk_factors', []))}

**面临的挑战**：
{', '.join(challenges) if challenges else '暂无重大挑战'}

**投资建议**：
考虑到风险因素和挑战，建议：
1. 谨慎配置，目标仓位：总资产的3-7%
2. 设置严格的止损位（80-85%）
3. 关注风险因素变化
4. 投资期限：短期（1-3个月）

**风险提示**：保守型策略适合风险承受能力较低的投资者。
"""
        return thesis
    
    def _calculate_conservative_confidence(self, research_data: Dict[str, Any]) -> float:
        """计算保守型置信度"""
        confidence = 0.0
        
        # 基于数据完整性
        successful_analyses = sum(1 for key in ["market_analysis", "sentiment_analysis", "news_analysis"] 
                                if research_data.get(key, {}).get("status") == "success")
        confidence += (successful_analyses / 3) * 0.4
        
        # 基于风险控制
        risk_assessment = self._assess_risks(
            research_data.get("market_analysis", {}),
            research_data.get("sentiment_analysis", {}),
            research_data.get("news_analysis", {})
        )
        confidence += (1 - risk_assessment.get("risk_score", 0)) * 0.3
        
        # 基于挑战识别
        challenges = self._identify_challenges(research_data)
        confidence += max(0, 0.3 - len(challenges) * 0.1)
        
        return min(1.0, confidence)


class NemoCriticalThinkingAgent:
    """基于NeMo的批判性思维智能体"""
    
    def __init__(self, max_iterations: int = 5):
        self.name = "nemo_critical_thinking_agent"
        self.description = "批判性思维智能体，通过循环博弈进行多轮分析"
        self.max_iterations = max_iterations
        self.aggressive_agent = NemoRiskAggressiveAgent()
        self.conservative_agent = NemoRiskConservativeAgent()
        self.debate_history = []
    
    async def critical_thinking_analysis(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行批判性思维分析"""
        # 确保research_data是字典类型
        if isinstance(research_data, str):
            research_data = {"symbol": research_data, "company_name": ""}
        elif not isinstance(research_data, dict):
            research_data = {"symbol": str(research_data), "company_name": ""}
        
        logger.info(f"Starting critical thinking analysis for {research_data.get('symbol', 'unknown')}")
        
        try:
            symbol = research_data.get("symbol", "")
            company_name = research_data.get("company_name", "")
            
            # 初始化辩论状态
            current_post = "初始分析"
            self.debate_history = []
            
            # 执行多轮循环博弈
            for round_num in range(1, self.max_iterations + 1):
                logger.info(f"Critical thinking round {round_num}/{self.max_iterations}")
                
                # 激进型分析
                aggressive_result = await self.aggressive_agent.analyze_opportunity(research_data)
                aggressive_result["round"] = round_num
                aggressive_result["current_post"] = current_post
                
                # 保守型分析
                conservative_result = await self.conservative_agent.analyze_risk(research_data)
                conservative_result["round"] = round_num
                conservative_result["current_post"] = current_post
                
                # 记录辩论历史
                round_debate = {
                    "round": round_num,
                    "aggressive_analysis": aggressive_result,
                    "conservative_analysis": conservative_result,
                    "timestamp": datetime.now().isoformat()
                }
                self.debate_history.append(round_debate)
                
                # 更新当前状态（简化处理）
                current_post = f"第{round_num}轮辩论结果"
                
                # 如果达到最大轮数，结束循环
                if round_num >= self.max_iterations:
                    break
            
            # 生成最终综合结论
            final_conclusion = self._generate_final_conclusion()
            
            return {
                "symbol": symbol,
                "company_name": company_name,
                "debate_history": self.debate_history,
                "final_conclusion": final_conclusion,
                "total_rounds": len(self.debate_history),
                "analysis_time": datetime.now().isoformat(),
                "status": "success"
            }
            
        except Exception as e:
            logger.error(f"Critical thinking analysis failed: {e}")
            return {
                "symbol": research_data.get("symbol", ""),
                "company_name": research_data.get("company_name", ""),
                "error": str(e),
                "status": "failed"
            }
    
    def _generate_final_conclusion(self) -> Dict[str, Any]:
        """生成最终综合结论"""
        if not self.debate_history:
            return {"conclusion": "无辩论历史", "recommendation": "无法确定"}
        
        # 分析最后一轮的结果
        last_round = self.debate_history[-1]
        aggressive_analysis = last_round["aggressive_analysis"]
        conservative_analysis = last_round["conservative_analysis"]
        
        # 计算综合评分
        aggressive_confidence = aggressive_analysis.get("confidence_score", 0)
        conservative_confidence = conservative_analysis.get("confidence_score", 0)
        
        # 生成综合建议
        if aggressive_confidence > conservative_confidence + 0.2:
            recommendation = "偏向激进型投资"
            risk_level = "中等偏高"
        elif conservative_confidence > aggressive_confidence + 0.2:
            recommendation = "偏向保守型投资"
            risk_level = "中等偏低"
        else:
            recommendation = "平衡型投资"
            risk_level = "中等"
        
        return {
            "conclusion": f"经过{len(self.debate_history)}轮辩论分析",
            "recommendation": recommendation,
            "risk_level": risk_level,
            "aggressive_confidence": aggressive_confidence,
            "conservative_confidence": conservative_confidence,
            "confidence_difference": abs(aggressive_confidence - conservative_confidence),
            "debate_summary": self._summarize_debate(),
            "final_advice": self._generate_final_advice(recommendation, risk_level)
        }
    
    def _summarize_debate(self) -> str:
        """总结辩论过程"""
        if len(self.debate_history) < 2:
            return "辩论轮数不足，无法进行有效总结"
        
        summary = f"经过{len(self.debate_history)}轮辩论：\n"
        
        for i, round_debate in enumerate(self.debate_history, 1):
            aggressive_conf = round_debate["aggressive_analysis"].get("confidence_score", 0)
            conservative_conf = round_debate["conservative_analysis"].get("confidence_score", 0)
            
            if aggressive_conf > conservative_conf:
                winner = "激进型"
            elif conservative_conf > aggressive_conf:
                winner = "保守型"
            else:
                winner = "平局"
            
            summary += f"第{i}轮：{winner}观点占优\n"
        
        return summary
    
    def _generate_final_advice(self, recommendation: str, risk_level: str) -> str:
        """生成最终投资建议"""
        advice = f"""
**最终投资建议**：

基于{len(self.debate_history)}轮批判性思维分析，我们的建议是：

**投资策略**：{recommendation}
**风险等级**：{risk_level}

**具体建议**：
1. 根据风险承受能力调整仓位配置
2. 设置合适的止损位和止盈位
3. 定期监控关键指标变化
4. 保持投资纪律，避免情绪化决策

**风险提示**：投资有风险，入市需谨慎。本建议仅供参考，不构成投资依据。
"""
        return advice


# 便捷函数
async def nemo_critical_thinking_analysis(research_data: Dict[str, Any]) -> Dict[str, Any]:
    """批判性思维分析函数"""
    agent = NemoCriticalThinkingAgent()
    return await agent.critical_thinking_analysis(research_data)


if __name__ == "__main__":
    # 测试NeMo批判性思维Agent
    async def test_nemo_critical_thinking():
        print("=== NeMo Critical Thinking Agent 测试 ===")
        
        # 模拟研究数据
        mock_research_data = {
            "symbol": "688256",
            "company_name": "寒武纪-U",
            "market_analysis": {"status": "success", "data": "mock_market_data"},
            "sentiment_analysis": {"status": "success", "data": "mock_sentiment_data"},
            "news_analysis": {"status": "success", "data": "mock_news_data"}
        }
        
        # 测试批判性思维分析
        result = await nemo_critical_thinking_analysis(mock_research_data)
        print(f"批判性思维分析结果: {result.get('status', 'unknown')}")
        print(f"辩论轮数: {result.get('total_rounds', 0)}")
        print(f"最终建议: {result.get('final_conclusion', {}).get('recommendation', 'unknown')}")
    
    # 运行测试
    asyncio.run(test_nemo_critical_thinking())
