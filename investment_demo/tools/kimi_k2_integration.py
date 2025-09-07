"""
Kimi K2 API 集成模块
提供更强大的AI推理能力用于投资分析
"""

import requests
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
import os


class KimiK2Analyzer:
    """Kimi K2 投资分析器"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("KIMI_K2_API_KEY")
        self.base_url = "https://api.moonshot.cn/v1"  # Kimi K2 API地址
        self.model = "moonshot-v1-8k"  # 或 "moonshot-v1-32k", "moonshot-v1-128k"
        
        if not self.api_key:
            raise ValueError("请设置 KIMI_K2_API_KEY 环境变量")
    
    def analyze_investment_opportunity(self, symbol: str, company_name: str = "", 
                                     market_data: Dict = None, 
                                     sentiment_data: Dict = None,
                                     news_data: Dict = None) -> Dict[str, Any]:
        """使用Kimi K2进行投资机会分析"""
        
        # 构建分析提示词
        prompt = self._build_analysis_prompt(symbol, company_name, market_data, sentiment_data, news_data)
        
        # 调用Kimi K2 API
        response = self._call_kimi_api(prompt)
        
        # 解析响应
        analysis_result = self._parse_analysis_response(response, symbol, company_name)
        
        return analysis_result
    
    def _build_analysis_prompt(self, symbol: str, company_name: str, 
                              market_data: Dict, sentiment_data: Dict, news_data: Dict) -> str:
        """构建分析提示词"""
        
        prompt = f"""
你是一位资深的投资分析师，请对以下股票进行专业的投资分析：

## 基本信息
- 股票代码: {symbol}
- 公司名称: {company_name or f"{symbol}公司"}

## 市场数据
{self._format_market_data(market_data) if market_data else "暂无市场数据"}

## 情绪数据
{self._format_sentiment_data(sentiment_data) if sentiment_data else "暂无情绪数据"}

## 新闻数据
{self._format_news_data(news_data) if news_data else "暂无新闻数据"}

## 分析要求
请按照以下结构进行专业分析：

### 1. 技术面分析
- 价格趋势分析
- 技术指标解读
- 支撑阻力位分析
- 技术面评分 (-1到1)

### 2. 基本面分析
- 财务指标分析
- 业务模式评估
- 行业地位分析
- 基本面评分 (-1到1)

### 3. 情绪面分析
- 投资者情绪评估
- 市场关注度分析
- 机构情绪判断
- 情绪面评分 (-1到1)

### 4. 新闻面分析
- 利好利空分析
- 事件影响评估
- 新闻趋势判断
- 新闻面评分 (-1到1)

### 5. 综合投资建议
- 综合评分计算
- 投资建议等级 (强烈买入/买入/持有/卖出/强烈卖出)
- 风险等级评估 (低/中等/高)
- 目标价格区间
- 止损位建议
- 仓位配置建议
- 投资期限建议

### 6. 关键催化剂
- 正面催化剂
- 负面风险因素
- 监控要点

请以专业的投资分析报告格式输出，确保分析深入、建议具体、风险提示充分。
"""
        
        return prompt
    
    def _format_market_data(self, market_data: Dict) -> str:
        """格式化市场数据"""
        if not market_data:
            return "暂无市场数据"
        
        formatted = "### 市场数据概览\n"
        if "current_price" in market_data:
            formatted += f"- 当前价格: {market_data['current_price']}\n"
        if "price_change" in market_data:
            formatted += f"- 涨跌幅: {market_data['price_change']}\n"
        if "volume" in market_data:
            formatted += f"- 成交量: {market_data['volume']}\n"
        if "market_cap" in market_data:
            formatted += f"- 市值: {market_data['market_cap']}\n"
        
        return formatted
    
    def _format_sentiment_data(self, sentiment_data: Dict) -> str:
        """格式化情绪数据"""
        if not sentiment_data:
            return "暂无情绪数据"
        
        formatted = "### 情绪数据概览\n"
        if "sentiment_score" in sentiment_data:
            formatted += f"- 情绪得分: {sentiment_data['sentiment_score']}\n"
        if "total_comments" in sentiment_data:
            formatted += f"- 总评论数: {sentiment_data['total_comments']}\n"
        if "positive_comments" in sentiment_data:
            formatted += f"- 看多评论: {sentiment_data['positive_comments']}\n"
        if "negative_comments" in sentiment_data:
            formatted += f"- 看空评论: {sentiment_data['negative_comments']}\n"
        
        return formatted
    
    def _format_news_data(self, news_data: Dict) -> str:
        """格式化新闻数据"""
        if not news_data:
            return "暂无新闻数据"
        
        formatted = "### 新闻数据概览\n"
        if "impact_score" in news_data:
            formatted += f"- 影响得分: {news_data['impact_score']}\n"
        if "positive_notices" in news_data:
            formatted += f"- 利好公告: {news_data['positive_notices']}\n"
        if "negative_notices" in news_data:
            formatted += f"- 利空公告: {news_data['negative_notices']}\n"
        
        return formatted
    
    def _call_kimi_api(self, prompt: str) -> str:
        """调用Kimi K2 API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "你是一位专业的投资分析师，具有丰富的股票分析经验。请提供专业、客观、深入的投资分析。"
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            
            result = response.json()
            return result["choices"][0]["message"]["content"]
        
        except requests.exceptions.RequestException as e:
            raise Exception(f"Kimi K2 API调用失败: {e}")
        except KeyError as e:
            raise Exception(f"Kimi K2 API响应格式错误: {e}")
    
    def _parse_analysis_response(self, response: str, symbol: str, company_name: str) -> Dict[str, Any]:
        """解析分析响应"""
        return {
            "symbol": symbol,
            "company_name": company_name or f"{symbol}公司",
            "analysis_time": datetime.now().isoformat(),
            "ai_model": "Kimi K2",
            "analysis_content": response,
            "analysis_type": "kimi_k2_enhanced"
        }
    
    def get_investment_recommendation(self, symbol: str, company_name: str = "") -> str:
        """获取投资建议"""
        try:
            # 这里可以集成其他数据源
            analysis = self.analyze_investment_opportunity(symbol, company_name)
            return analysis["analysis_content"]
        except Exception as e:
            return f"❌ Kimi K2分析失败: {e}"


class HybridAnalyzer:
    """混合分析器 - 结合Kimi K2和传统分析"""
    
    def __init__(self, kimi_api_key: str = None):
        self.kimi_analyzer = KimiK2Analyzer(kimi_api_key) if kimi_api_key else None
        self.traditional_analyzer = None  # 可以集成传统分析器
    
    def comprehensive_analysis(self, symbol: str, company_name: str = "", 
                             use_kimi: bool = True) -> Dict[str, Any]:
        """综合分析 - 可选择使用Kimi K2"""
        
        if use_kimi and self.kimi_analyzer:
            try:
                # 使用Kimi K2进行增强分析
                kimi_result = self.kimi_analyzer.analyze_investment_opportunity(symbol, company_name)
                return {
                    "success": True,
                    "analyzer": "Kimi K2 Enhanced",
                    "data": kimi_result,
                    "message": f"使用Kimi K2成功分析 {symbol}"
                }
            except Exception as e:
                # 如果Kimi K2失败，回退到传统分析
                return {
                    "success": False,
                    "analyzer": "Kimi K2 Failed",
                    "error": str(e),
                    "fallback": "建议使用传统分析器"
                }
        else:
            # 使用传统分析器
            return {
                "success": True,
                "analyzer": "Traditional",
                "message": "使用传统分析器"
            }


def kimi_k2_analysis(symbol: str, company_name: str = "", api_key: str = None) -> str:
    """Kimi K2分析函数"""
    try:
        analyzer = KimiK2Analyzer(api_key)
        result = analyzer.get_investment_recommendation(symbol, company_name)
        return result
    except Exception as e:
        return f"❌ Kimi K2分析失败: {e}"


if __name__ == "__main__":
    # 测试Kimi K2集成
    print("=== Kimi K2 投资分析测试 ===")
    
    # 需要设置API密钥
    api_key = os.getenv("KIMI_K2_API_KEY")
    if not api_key:
        print("❌ 请设置 KIMI_K2_API_KEY 环境变量")
        print("示例: export KIMI_K2_API_KEY='your_api_key_here'")
    else:
        print("✅ Kimi K2 API密钥已设置")
        
        # 测试分析
        result = kimi_k2_analysis("688256", "寒武纪-U", api_key)
        print("\n📊 分析结果:")
        print(result)
