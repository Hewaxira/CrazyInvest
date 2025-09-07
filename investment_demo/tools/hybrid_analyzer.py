"""
混合分析器
支持多种LLM API的智能切换和组合使用
"""

import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from investment_demo.config.api_config import APIConfig, LLMProvider
from investment_demo.tools.kimi_k2_integration import KimiK2Analyzer
from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis


class HybridInvestmentAnalyzer:
    """混合投资分析器"""
    
    def __init__(self, primary_provider: str = "auto"):
        self.config_manager = APIConfig()
        self.primary_provider = primary_provider
        self.analyzers = {}
        self._initialize_analyzers()
    
    def _initialize_analyzers(self):
        """初始化分析器"""
        available_providers = self.config_manager.get_available_providers()
        
        # 初始化Kimi K2分析器
        if LLMProvider.KIMI_K2 in available_providers:
            try:
                self.analyzers["kimi_k2"] = KimiK2Analyzer()
                print("✅ Kimi K2分析器已初始化")
            except Exception as e:
                print(f"⚠️ Kimi K2分析器初始化失败: {e}")
        
        # 初始化传统分析器
        self.analyzers["traditional"] = None  # 使用现有的综合分析器
        print("✅ 传统分析器已初始化")
    
    def analyze_investment(self, symbol: str, company_name: str = "", 
                          analysis_type: str = "hybrid") -> Dict[str, Any]:
        """混合投资分析"""
        
        if analysis_type == "hybrid":
            return self._hybrid_analysis(symbol, company_name)
        elif analysis_type == "kimi_k2":
            return self._kimi_k2_analysis(symbol, company_name)
        elif analysis_type == "traditional":
            return self._traditional_analysis(symbol, company_name)
        else:
            return self._auto_analysis(symbol, company_name)
    
    def _hybrid_analysis(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """混合分析 - 结合多种分析器"""
        results = {}
        
        # 1. 传统分析
        try:
            traditional_result = self._traditional_analysis(symbol, company_name)
            results["traditional"] = {
                "success": True,
                "data": traditional_result,
                "analyzer": "Traditional"
            }
        except Exception as e:
            results["traditional"] = {
                "success": False,
                "error": str(e),
                "analyzer": "Traditional"
            }
        
        # 2. Kimi K2分析（如果可用）
        if "kimi_k2" in self.analyzers:
            try:
                kimi_result = self._kimi_k2_analysis(symbol, company_name)
                results["kimi_k2"] = {
                    "success": True,
                    "data": kimi_result,
                    "analyzer": "Kimi K2"
                }
            except Exception as e:
                results["kimi_k2"] = {
                    "success": False,
                    "error": str(e),
                    "analyzer": "Kimi K2"
                }
        
        # 3. 生成综合报告
        return self._generate_hybrid_report(symbol, company_name, results)
    
    def _kimi_k2_analysis(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """Kimi K2分析"""
        if "kimi_k2" not in self.analyzers:
            raise Exception("Kimi K2分析器不可用")
        
        analyzer = self.analyzers["kimi_k2"]
        result = analyzer.analyze_investment_opportunity(symbol, company_name)
        
        return {
            "symbol": symbol,
            "company_name": company_name,
            "analysis_time": datetime.now().isoformat(),
            "analyzer": "Kimi K2",
            "analysis_content": result["analysis_content"],
            "analysis_type": "kimi_k2_enhanced"
        }
    
    def _traditional_analysis(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """传统分析"""
        result = comprehensive_investment_analysis(symbol, company_name)
        
        return {
            "symbol": symbol,
            "company_name": company_name,
            "analysis_time": datetime.now().isoformat(),
            "analyzer": "Traditional",
            "analysis_content": result,
            "analysis_type": "traditional"
        }
    
    def _auto_analysis(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """自动选择最优分析器"""
        # 根据场景自动选择
        if "kimi_k2" in self.analyzers:
            # 优先使用Kimi K2进行复杂分析
            return self._kimi_k2_analysis(symbol, company_name)
        else:
            # 回退到传统分析
            return self._traditional_analysis(symbol, company_name)
    
    def _generate_hybrid_report(self, symbol: str, company_name: str, 
                               results: Dict[str, Any]) -> Dict[str, Any]:
        """生成混合分析报告"""
        
        # 统计成功和失败的分析器
        successful_analyzers = [k for k, v in results.items() if v["success"]]
        failed_analyzers = [k for k, v in results.items() if not v["success"]]
        
        # 生成综合报告
        report = f"""
# {company_name or symbol}({symbol}) 混合投资分析报告

## 📊 分析概览
- **分析时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **成功分析器**: {', '.join(successful_analyzers)}
- **失败分析器**: {', '.join(failed_analyzers) if failed_analyzers else '无'}

## 🔍 分析结果对比

"""
        
        # 添加各分析器的结果
        for analyzer_name, result in results.items():
            if result["success"]:
                report += f"""
### {result['analyzer']} 分析结果
{result['data']['analysis_content'][:500]}...
"""
            else:
                report += f"""
### {result['analyzer']} 分析结果
❌ 分析失败: {result['error']}
"""
        
        # 添加综合建议
        report += """
## 🎯 综合投资建议

基于多个分析器的结果，我们提供以下综合建议：

### 分析器一致性
- 如果多个分析器给出相似结论，建议的可靠性更高
- 如果分析器结论差异较大，建议谨慎决策

### 风险提示
- 投资有风险，入市需谨慎
- 建议结合多个信息源进行决策
- 定期监控投资组合表现

---
*本报告基于多个AI分析器的结果，仅供参考*
"""
        
        return {
            "symbol": symbol,
            "company_name": company_name,
            "analysis_time": datetime.now().isoformat(),
            "analyzer": "Hybrid",
            "analysis_content": report,
            "analysis_type": "hybrid",
            "results": results,
            "successful_analyzers": successful_analyzers,
            "failed_analyzers": failed_analyzers
        }
    
    def get_analyzer_status(self) -> Dict[str, Any]:
        """获取分析器状态"""
        status = {
            "available_analyzers": list(self.analyzers.keys()),
            "api_providers": self.config_manager.get_available_providers(),
            "primary_provider": self.primary_provider
        }
        
        # 检查各分析器的可用性
        for name, analyzer in self.analyzers.items():
            if analyzer is not None:
                status[f"{name}_status"] = "可用"
            else:
                status[f"{name}_status"] = "不可用"
        
        return status
    
    def switch_primary_provider(self, provider: str):
        """切换主要提供商"""
        self.primary_provider = provider
        print(f"✅ 主要提供商已切换为: {provider}")


def hybrid_investment_analysis(symbol: str, company_name: str = "", 
                              analysis_type: str = "hybrid") -> str:
    """混合投资分析函数"""
    try:
        analyzer = HybridInvestmentAnalyzer()
        result = analyzer.analyze_investment(symbol, company_name, analysis_type)
        return result["analysis_content"]
    except Exception as e:
        return f"❌ 混合分析失败: {e}"


if __name__ == "__main__":
    # 测试混合分析器
    print("=== 混合投资分析器测试 ===")
    
    analyzer = HybridInvestmentAnalyzer()
    
    print("\n📊 分析器状态:")
    status = analyzer.get_analyzer_status()
    for key, value in status.items():
        print(f"  {key}: {value}")
    
    print("\n🔍 测试分析:")
    result = hybrid_investment_analysis("688256", "寒武纪-U", "hybrid")
    print(result[:500] + "..." if len(result) > 500 else result)
