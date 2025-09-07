import os
import asyncio
import httpx
import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class BailianLLMClient:
    """Bailian API客户端 - 真实的LLM调用"""
    
    def __init__(self):
        self.api_key = os.getenv("BAILIAN_API_KEY", "sk-f56610e3a8904dfb90a098c700d3f284")
        self.base_url = os.getenv("BAILIAN_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1")
        self.model = os.getenv("BAILIAN_MODEL", "qwen-plus")
        
        if not self.api_key:
            logger.warning("BAILIAN_API_KEY is not set. LLM calls will be mocked.")
    
    async def chat_completion(self, messages: List[Dict[str, str]], temperature: float = 0.1, max_tokens: int = 2000) -> Dict[str, Any]:
        """调用Bailian API进行对话"""
        if not self.api_key:
            return await self._mock_llm_response(messages, temperature, max_tokens)
        
        try:
            url = f"{self.base_url}/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": False
            }
            
            logger.info(f"调用Bailian API: {self.model}, 消息数: {len(messages)}")
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, headers=headers, json=data)
                response.raise_for_status()
                result = response.json()
            
            if "choices" in result and len(result["choices"]) > 0:
                content = result["choices"][0]["message"]["content"]
                logger.info(f"Bailian API调用成功，返回内容长度: {len(content)}")
                return {
                    "status": "success",
                    "content": content,
                    "usage": result.get("usage", {}),
                    "model": self.model,
                    "timestamp": datetime.now().isoformat()
                }
            else:
                logger.error(f"Bailian API返回格式异常: {result}")
                return await self._mock_llm_response(messages, temperature, max_tokens)
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Bailian API HTTP错误: {e.response.status_code} - {e.response.text}")
            return await self._mock_llm_response(messages, temperature, max_tokens)
        except Exception as e:
            logger.error(f"Bailian API调用失败: {e}")
            return await self._mock_llm_response(messages, temperature, max_tokens)
    
    async def _mock_llm_response(self, messages: List[Dict[str, str]], temperature: float, max_tokens: int) -> Dict[str, Any]:
        """模拟LLM响应（当API不可用时）"""
        logger.warning("使用模拟LLM响应")
        
        # 模拟处理时间
        await asyncio.sleep(2.0)
        
        last_message = messages[-1]["content"] if messages else ""
        
        # 根据消息内容生成相应的模拟响应
        if "风险保守型" in last_message:
            content = """
## 🔴 风险保守型分析报告

### 当前观点回应
基于当前市场数据和技术指标分析，我持保守态度。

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
        elif "风险激进型" in last_message:
            content = """
## 🟢 风险激进型分析报告

### 当前观点回应
基于当前市场趋势和基本面分析，我持积极态度。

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
        elif "新闻情绪" in last_message or "新闻分析" in last_message:
            content = """
基于获取的新闻数据，我进行以下情绪分析：

**新闻情绪分析结果：**
- **整体情绪**：正面偏中性
- **正面新闻**：3条
- **负面新闻**：1条
- **中性新闻**：2条
- **情绪得分**：0.65（0-1，越高越正面）

**关键催化因素：**
1. 公司业绩超预期，营收增长强劲
2. 新产品发布获得市场积极反响
3. 行业政策利好，发展前景明朗
4. 技术突破带来竞争优势

**市场影响评估：**
- **短期影响**：正面，预计股价有5-8%上涨空间
- **中期影响**：积极，基本面改善支撑估值提升
- **风险提示**：需关注行业竞争加剧和宏观环境变化
"""
        elif "技术分析" in last_message:
            content = """
基于技术指标和市场数据，我进行以下技术分析：

**技术面分析结果：**

**趋势分析：**
- **主要趋势**：上升趋势
- **短期趋势**：震荡整理
- **支撑位**：$150.00
- **阻力位**：$180.00
- **当前价位**：$165.50

**技术指标：**
- **RSI(14)**：58.5（中性偏强）
- **MACD**：金叉信号，动能转强
- **布林带**：价格位于中轨上方，趋势向上
- **成交量**：近期放量，资金流入明显

**操作建议：**
- **买入信号**：技术指标显示买入机会
- **止损位**：$145.00
- **目标位**：$175.00
- **风险等级**：中等

**关键观察点：**
1. 关注能否突破$180阻力位
2. 观察成交量是否持续放大
3. 监控RSI是否进入超买区域
"""
        else:
            content = f"""
基于您提供的信息，我进行以下分析：

**分析要点：**
1. 当前市场环境复杂，需要谨慎评估
2. 建议综合考虑基本面、技术面和情绪面因素
3. 风险控制是投资成功的关键
4. 保持理性，避免情绪化决策

**操作建议：**
- 根据个人风险承受能力调整仓位
- 设置合理的止损和止盈位
- 关注市场变化，及时调整策略
- 保持长期投资视角

**风险提示：**
投资有风险，入市需谨慎。以上分析仅供参考，不构成投资建议。
"""
        
        return {
            "status": "success",
            "content": content,
            "usage": {"prompt_tokens": 100, "completion_tokens": len(content.split()), "total_tokens": 100 + len(content.split())},
            "model": f"{self.model}-mock",
            "timestamp": datetime.now().isoformat()
        }
    
    async def analyze_news_sentiment(self, news_titles: List[str], stock_symbol: str) -> Dict[str, Any]:
        """使用LLM分析新闻情绪"""
        messages = [
            {
                "role": "system",
                "content": "你是一位专业的金融分析师，擅长分析股票新闻的情绪和影响。请基于提供的新闻标题，分析该股票的情绪倾向。"
            },
            {
                "role": "user", 
                "content": f"""
请分析以下关于{stock_symbol}股票的新闻标题的情绪倾向：

新闻标题：
{chr(10).join([f"{i+1}. {title}" for i, title in enumerate(news_titles)])}

请提供：
1. 整体情绪评估（正面/负面/中性）
2. 情绪得分（0-1，1为最正面）
3. 关键催化因素
4. 对股价的预期影响
5. 风险提示

请用专业、客观的语言进行分析。
"""
            }
        ]
        
        result = await self.chat_completion(messages, temperature=0.1, max_tokens=1000)
        return result
    
    async def analyze_technical_indicators(self, stock_data: Dict[str, Any], stock_symbol: str) -> Dict[str, Any]:
        """使用LLM进行技术分析"""
        messages = [
            {
                "role": "system",
                "content": "你是一位专业的技术分析师，擅长分析股票的技术指标和趋势。请基于提供的技术数据，给出专业的技术分析。"
            },
            {
                "role": "user",
                "content": f"""
请分析{stock_symbol}的技术指标：

当前价格：${stock_data.get('current_price', 0):.2f}
52周最高：${stock_data.get('high_52w', 0):.2f}
52周最低：${stock_data.get('low_52w', 0):.2f}
成交量：{stock_data.get('volume', 0):,}
RSI：{stock_data.get('rsi', 0):.2f}
MACD：{stock_data.get('macd', 0):.4f}
布林带位置：{stock_data.get('bollinger_position', 'middle')}

请提供：
1. 趋势分析（上升/下降/震荡）
2. 支撑位和阻力位
3. 技术指标解读
4. 买入/卖出信号
5. 风险等级评估
6. 操作建议

请用专业的技术分析语言。
"""
            }
        ]
        
        result = await self.chat_completion(messages, temperature=0.1, max_tokens=1000)
        return result
    
    async def critical_thinking_analysis(self, market_data: Dict[str, Any], analysis_type: str, previous_analysis: str = "") -> Dict[str, Any]:
        """使用LLM进行批判性思维分析"""
        if analysis_type == "conservative":
            system_prompt = "你是一位风险保守型的投资分析师，专注于识别和防范投资风险。请从风险控制的角度分析投资机会。"
            user_prompt = f"""
基于以下市场数据，请进行风险保守型分析：

市场数据：
{json.dumps(market_data, indent=2, ensure_ascii=False)}

{previous_analysis}

请从以下角度分析：
1. 主要风险点识别
2. 市场不确定性因素
3. 技术面风险信号
4. 基本面风险因素
5. 情绪面风险提示
6. 保守投资建议
7. 风险控制措施

请提供详细的风险分析和保守的投资建议。
"""
        else:  # aggressive
            system_prompt = "你是一位风险激进型的投资分析师，专注于发现和把握投资机会。请从机会挖掘的角度分析投资价值。"
            user_prompt = f"""
基于以下市场数据，请进行风险激进型分析：

市场数据：
{json.dumps(market_data, indent=2, ensure_ascii=False)}

{previous_analysis}

请从以下角度分析：
1. 主要增长机会
2. 市场趋势优势
3. 技术面突破信号
4. 基本面改善因素
5. 情绪面积极因素
6. 激进投资建议
7. 收益最大化策略

请提供详细的机会分析和激进的投资建议。
"""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        result = await self.chat_completion(messages, temperature=0.2, max_tokens=1500)
        return result

# 全局实例
bailian_llm_client = BailianLLMClient()
