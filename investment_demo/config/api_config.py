"""
API配置管理
支持多种LLM API的切换和配置
"""

import os
from typing import Dict, Any, Optional
from enum import Enum


class LLMProvider(Enum):
    """LLM提供商枚举"""
    BAILIAN = "bailian"
    KIMI_K2 = "kimi_k2"
    OPENAI = "openai"
    CLAUDE = "claude"


class APIConfig:
    """API配置管理类"""
    
    def __init__(self):
        self.configs = {
            LLMProvider.BAILIAN: {
                "name": "百炼API",
                "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
                "model": "qwen-plus",
                "api_key": os.getenv("DASHSCOPE_API_KEY"),
                "cost_per_1k_tokens": 0.002,  # 估算成本
                "max_tokens": 4000,
                "strengths": ["中文理解", "成本效益", "稳定性"],
                "weaknesses": ["推理能力", "代码生成"]
            },
            LLMProvider.KIMI_K2: {
                "name": "Kimi K2",
                "base_url": "https://api.moonshot.cn/v1",
                "model": "moonshot-v1-8k",
                "api_key": os.getenv("KIMI_K2_API_KEY"),
                "cost_per_1k_tokens": 0.012,  # 估算成本
                "max_tokens": 8000,
                "strengths": ["推理能力", "中文理解", "代码生成", "多模态"],
                "weaknesses": ["成本较高"]
            },
            LLMProvider.OPENAI: {
                "name": "OpenAI GPT",
                "base_url": "https://api.openai.com/v1",
                "model": "gpt-3.5-turbo",
                "api_key": os.getenv("OPENAI_API_KEY"),
                "cost_per_1k_tokens": 0.0015,
                "max_tokens": 4000,
                "strengths": ["通用性", "稳定性", "生态丰富"],
                "weaknesses": ["中文理解", "成本"]
            },
            LLMProvider.CLAUDE: {
                "name": "Claude",
                "base_url": "https://api.anthropic.com/v1",
                "model": "claude-3-sonnet-20240229",
                "api_key": os.getenv("CLAUDE_API_KEY"),
                "cost_per_1k_tokens": 0.003,
                "max_tokens": 4000,
                "strengths": ["推理能力", "安全性", "长文本"],
                "weaknesses": ["中文理解", "成本"]
            }
        }
    
    def get_config(self, provider: LLMProvider) -> Dict[str, Any]:
        """获取指定提供商的配置"""
        return self.configs.get(provider, {})
    
    def get_available_providers(self) -> list:
        """获取可用的API提供商"""
        available = []
        for provider, config in self.configs.items():
            if config.get("api_key"):
                available.append(provider)
        return available
    
    def compare_providers(self) -> Dict[str, Any]:
        """比较不同提供商的优劣"""
        comparison = {
            "cost_comparison": {},
            "capability_comparison": {},
            "recommendation": {}
        }
        
        for provider, config in self.configs.items():
            if config.get("api_key"):
                comparison["cost_comparison"][provider.value] = {
                    "cost_per_1k": config["cost_per_1k_tokens"],
                    "max_tokens": config["max_tokens"]
                }
                
                comparison["capability_comparison"][provider.value] = {
                    "strengths": config["strengths"],
                    "weaknesses": config["weaknesses"]
                }
        
        # 生成推荐
        comparison["recommendation"] = self._generate_recommendation()
        
        return comparison
    
    def _generate_recommendation(self) -> Dict[str, str]:
        """生成使用推荐"""
        return {
            "investment_analysis": "Kimi K2 - 推理能力强，适合复杂投资分析",
            "cost_effective": "Bailian - 成本低，适合大量调用",
            "general_purpose": "OpenAI - 通用性强，生态丰富",
            "safety_critical": "Claude - 安全性高，适合敏感场景"
        }
    
    def get_optimal_provider(self, use_case: str) -> Optional[LLMProvider]:
        """根据使用场景获取最优提供商"""
        recommendations = {
            "investment_analysis": LLMProvider.KIMI_K2,
            "cost_effective": LLMProvider.BAILIAN,
            "general_purpose": LLMProvider.OPENAI,
            "safety_critical": LLMProvider.CLAUDE
        }
        
        provider = recommendations.get(use_case)
        if provider and provider in self.get_available_providers():
            return provider
        
        # 如果没有找到合适的，返回第一个可用的
        available = self.get_available_providers()
        return available[0] if available else None


def get_api_config(provider: str = None) -> Dict[str, Any]:
    """获取API配置"""
    config_manager = APIConfig()
    
    if provider:
        try:
            provider_enum = LLMProvider(provider)
            return config_manager.get_config(provider_enum)
        except ValueError:
            return {}
    
    # 返回默认配置（Bailian）
    return config_manager.get_config(LLMProvider.BAILIAN)


def compare_apis() -> Dict[str, Any]:
    """比较不同API的优劣"""
    config_manager = APIConfig()
    return config_manager.compare_providers()


if __name__ == "__main__":
    # 测试API配置
    print("=== API配置管理测试 ===")
    
    config_manager = APIConfig()
    
    print("\n📊 可用API提供商:")
    available = config_manager.get_available_providers()
    for provider in available:
        config = config_manager.get_config(provider)
        print(f"  ✅ {config['name']} - {provider.value}")
    
    print("\n🔍 API对比分析:")
    comparison = config_manager.compare_providers()
    
    print("\n💰 成本对比:")
    for provider, cost_info in comparison["cost_comparison"].items():
        print(f"  {provider}: ${cost_info['cost_per_1k']}/1K tokens")
    
    print("\n🎯 使用推荐:")
    for use_case, recommendation in comparison["recommendation"].items():
        print(f"  {use_case}: {recommendation}")
    
    print("\n💡 最优提供商选择:")
    optimal = config_manager.get_optimal_provider("investment_analysis")
    if optimal:
        config = config_manager.get_config(optimal)
        print(f"  投资分析场景推荐: {config['name']}")
    else:
        print("  没有可用的API提供商")
