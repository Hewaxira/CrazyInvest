"""
基于NVIDIA NeMo Agent Toolkit的工作流运行器
使用真实的NeMo架构来运行投资分析工作流
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
import logging

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 导入NeMo Agent Toolkit相关模块
try:
    from nat.builder import Builder
    from nat.data_models import Config
    from nat.runtime import Runtime
    from nat.tool import ToolContext
    NEMO_AVAILABLE = True
except ImportError:
    # 如果NeMo Agent Toolkit不可用，使用模拟实现
    NEMO_AVAILABLE = False
    print("⚠️ NVIDIA NeMo Agent Toolkit not available, using mock implementation")
    
    # 创建模拟的NeMo组件
    class Builder:
        def __init__(self):
            pass
        
        def build_workflow(self, config):
            return {"mock_workflow": True}
    
    class Config:
        @staticmethod
        def from_yaml(path):
            return Config()
    
    class Runtime:
        def __init__(self):
            pass
        
        async def run_workflow(self, workflow, input_data):
            return {"mock_result": True, "input": input_data}
    
    class ToolContext:
        def __init__(self):
            pass

# 导入自定义工具
from investment_demo.tools.nemo_stock_tools import (
    StockMarketDataTool,
    SentimentAnalysisTool,
    NewsAnalysisTool,
    TechnicalAnalysisTool,
    PortfolioManagerTool
)

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NeMoInvestmentWorkflowRunner:
    """基于NeMo Agent Toolkit的投资分析工作流运行器"""
    
    def __init__(self, config_path: str = "configs/nemo_investment_config.yml"):
        self.config_path = config_path
        self.builder = None
        self.runtime = None
        self.workflows = {}
        self.tools = {}
        
        if NEMO_AVAILABLE:
            self._initialize_nemo()
        else:
            self._initialize_mock()
    
    def _initialize_nemo(self):
        """初始化NeMo组件"""
        try:
            # 创建Builder
            self.builder = Builder()
            
            # 加载配置
            config = Config.from_yaml(self.config_path)
            
            # 注册自定义工具
            self._register_custom_tools()
            
            # 构建工作流
            self._build_workflows(config)
            
            # 创建Runtime
            self.runtime = Runtime()
            
            logger.info("✅ NeMo components initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize NeMo components: {e}")
            self._initialize_mock()
    
    def _initialize_mock(self):
        """初始化模拟组件"""
        logger.info("Using mock implementation")
        self.builder = None
        self.runtime = None
    
    def _register_custom_tools(self):
        """注册自定义工具"""
        try:
            # 注册工具
            self.tools = {
                "stock_market_data": StockMarketDataTool(),
                "sentiment_analysis": SentimentAnalysisTool(),
                "news_analysis": NewsAnalysisTool(),
                "technical_analysis": TechnicalAnalysisTool(),
                "portfolio_manager": PortfolioManagerTool()
            }
            
            logger.info(f"✅ Registered {len(self.tools)} custom tools")
            
        except Exception as e:
            logger.error(f"Failed to register custom tools: {e}")
    
    def _build_workflows(self, config: Config):
        """构建工作流"""
        try:
            if not self.builder:
                return
            
            # 构建各种工作流
            workflow_configs = config.workflows if hasattr(config, 'workflows') else {}
            
            for workflow_name, workflow_config in workflow_configs.items():
                try:
                    workflow = self.builder.build_workflow(workflow_config)
                    self.workflows[workflow_name] = workflow
                    logger.info(f"✅ Built workflow: {workflow_name}")
                except Exception as e:
                    logger.error(f"Failed to build workflow {workflow_name}: {e}")
            
        except Exception as e:
            logger.error(f"Failed to build workflows: {e}")
    
    async def run_basic_investment_analysis(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """运行基础投资分析工作流"""
        try:
            if NEMO_AVAILABLE and "basic_investment_analysis" in self.workflows:
                # 使用NeMo工作流
                workflow = self.workflows["basic_investment_analysis"]
                input_data = {
                    "symbol": symbol,
                    "company_name": company_name,
                    "analysis_type": "basic"
                }
                
                result = await self.runtime.run_workflow(workflow, input_data)
                return {
                    "workflow_type": "nemo_basic_analysis",
                    "symbol": symbol,
                    "company_name": company_name,
                    "result": result,
                    "status": "success"
                }
            else:
                # 使用模拟实现
                return await self._mock_basic_analysis(symbol, company_name)
                
        except Exception as e:
            logger.error(f"Basic investment analysis failed: {e}")
            return {
                "workflow_type": "basic_analysis",
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    async def run_deep_research_analysis(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """运行深度研究分析工作流"""
        try:
            if NEMO_AVAILABLE and "deep_research_analysis" in self.workflows:
                # 使用NeMo工作流
                workflow = self.workflows["deep_research_analysis"]
                input_data = {
                    "symbol": symbol,
                    "company_name": company_name,
                    "analysis_type": "deep_research"
                }
                
                result = await self.runtime.run_workflow(workflow, input_data)
                return {
                    "workflow_type": "nemo_deep_research",
                    "symbol": symbol,
                    "company_name": company_name,
                    "result": result,
                    "status": "success"
                }
            else:
                # 使用模拟实现
                return await self._mock_deep_research(symbol, company_name)
                
        except Exception as e:
            logger.error(f"Deep research analysis failed: {e}")
            return {
                "workflow_type": "deep_research",
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    async def run_portfolio_management(self, user_id: str, action: str, **kwargs) -> Dict[str, Any]:
        """运行投资组合管理工作流"""
        try:
            if NEMO_AVAILABLE and "portfolio_management" in self.workflows:
                # 使用NeMo工作流
                workflow = self.workflows["portfolio_management"]
                input_data = {
                    "user_id": user_id,
                    "action": action,
                    **kwargs
                }
                
                result = await self.runtime.run_workflow(workflow, input_data)
                return {
                    "workflow_type": "nemo_portfolio_management",
                    "user_id": user_id,
                    "action": action,
                    "result": result,
                    "status": "success"
                }
            else:
                # 使用模拟实现
                return await self._mock_portfolio_management(user_id, action, **kwargs)
                
        except Exception as e:
            logger.error(f"Portfolio management failed: {e}")
            return {
                "workflow_type": "portfolio_management",
                "user_id": user_id,
                "action": action,
                "error": str(e),
                "status": "failed"
            }
    
    async def run_critical_thinking_analysis(self, symbol: str, company_name: str = "") -> Dict[str, Any]:
        """运行批判性思维分析工作流"""
        try:
            if NEMO_AVAILABLE and "critical_thinking_analysis" in self.workflows:
                # 使用NeMo工作流
                workflow = self.workflows["critical_thinking_analysis"]
                input_data = {
                    "symbol": symbol,
                    "company_name": company_name,
                    "analysis_type": "critical_thinking"
                }
                
                result = await self.runtime.run_workflow(workflow, input_data)
                return {
                    "workflow_type": "nemo_critical_thinking",
                    "symbol": symbol,
                    "company_name": company_name,
                    "result": result,
                    "status": "success"
                }
            else:
                # 使用模拟实现
                return await self._mock_critical_thinking(symbol, company_name)
                
        except Exception as e:
            logger.error(f"Critical thinking analysis failed: {e}")
            return {
                "workflow_type": "critical_thinking",
                "symbol": symbol,
                "company_name": company_name,
                "error": str(e),
                "status": "failed"
            }
    
    async def _mock_basic_analysis(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """模拟基础分析"""
        from investment_demo.tools.nemo_stock_tools import (
            get_stock_market_data,
            analyze_sentiment,
            analyze_news,
            perform_technical_analysis
        )
        
        # 并行执行多个分析任务
        tasks = [
            get_stock_market_data(symbol),
            analyze_sentiment(symbol),
            analyze_news(symbol),
            perform_technical_analysis(symbol)
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        return {
            "workflow_type": "mock_basic_analysis",
            "symbol": symbol,
            "company_name": company_name,
            "market_data": results[0] if not isinstance(results[0], Exception) else {"error": str(results[0])},
            "sentiment_analysis": results[1] if not isinstance(results[1], Exception) else {"error": str(results[1])},
            "news_analysis": results[2] if not isinstance(results[2], Exception) else {"error": str(results[2])},
            "technical_analysis": results[3] if not isinstance(results[3], Exception) else {"error": str(results[3])},
            "status": "success"
        }
    
    async def _mock_deep_research(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """模拟深度研究"""
        # 先进行基础分析
        basic_analysis = await self._mock_basic_analysis(symbol, company_name)
        
        # 添加深度分析逻辑
        from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
        
        try:
            comprehensive_analysis = comprehensive_investment_analysis(symbol, company_name)
            basic_analysis["comprehensive_analysis"] = comprehensive_analysis
            basic_analysis["workflow_type"] = "mock_deep_research"
        except Exception as e:
            basic_analysis["comprehensive_analysis"] = {"error": str(e)}
        
        return basic_analysis
    
    async def _mock_portfolio_management(self, user_id: str, action: str, **kwargs) -> Dict[str, Any]:
        """模拟投资组合管理"""
        from investment_demo.tools.nemo_stock_tools import manage_portfolio
        
        result = await manage_portfolio(action, user_id, **kwargs)
        result["workflow_type"] = "mock_portfolio_management"
        return result
    
    async def _mock_critical_thinking(self, symbol: str, company_name: str) -> Dict[str, Any]:
        """模拟批判性思维分析"""
        # 获取基础分析数据
        basic_analysis = await self._mock_basic_analysis(symbol, company_name)
        
        # 模拟多轮辩论分析
        debate_rounds = []
        for round_num in range(1, 4):  # 3轮辩论
            aggressive_analysis = {
                "round": round_num,
                "perspective": "aggressive",
                "confidence": 0.7 + (round_num * 0.1),
                "recommendation": "strong_buy",
                "reasoning": f"Round {round_num}: Strong growth potential identified"
            }
            
            conservative_analysis = {
                "round": round_num,
                "perspective": "conservative",
                "confidence": 0.6 - (round_num * 0.05),
                "recommendation": "hold",
                "reasoning": f"Round {round_num}: Risk factors need consideration"
            }
            
            debate_rounds.append({
                "round": round_num,
                "aggressive": aggressive_analysis,
                "conservative": conservative_analysis
            })
        
        # 生成最终结论
        final_conclusion = {
            "recommendation": "balanced_buy",
            "confidence": 0.65,
            "risk_level": "medium",
            "reasoning": "Balanced approach considering both growth potential and risk factors"
        }
        
        return {
            "workflow_type": "mock_critical_thinking",
            "symbol": symbol,
            "company_name": company_name,
            "basic_analysis": basic_analysis,
            "debate_rounds": debate_rounds,
            "final_conclusion": final_conclusion,
            "status": "success"
        }
    
    def get_available_workflows(self) -> List[str]:
        """获取可用工作流列表"""
        if NEMO_AVAILABLE:
            return list(self.workflows.keys())
        else:
            return ["mock_basic_analysis", "mock_deep_research", "mock_portfolio_management", "mock_critical_thinking"]
    
    def get_available_tools(self) -> List[str]:
        """获取可用工具列表"""
        # 在模拟模式下，返回我们定义的工具名称
        if not NEMO_AVAILABLE:
            return [
                "stock_market_data",
                "sentiment_analysis", 
                "news_analysis",
                "technical_analysis",
                "portfolio_manager"
            ]
        # 在真实NeMo模式下，返回注册的工具
        return list(self.tools.keys())


# 全局工作流运行器实例
_workflow_runner = None

def get_workflow_runner() -> NeMoInvestmentWorkflowRunner:
    """获取工作流运行器实例"""
    global _workflow_runner
    if _workflow_runner is None:
        _workflow_runner = NeMoInvestmentWorkflowRunner()
    return _workflow_runner


# 便捷函数
async def run_basic_investment_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """运行基础投资分析"""
    runner = get_workflow_runner()
    return await runner.run_basic_investment_analysis(symbol, company_name)


async def run_deep_research_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """运行深度研究分析"""
    runner = get_workflow_runner()
    return await runner.run_deep_research_analysis(symbol, company_name)


async def run_portfolio_management(user_id: str, action: str, **kwargs) -> Dict[str, Any]:
    """运行投资组合管理"""
    runner = get_workflow_runner()
    return await runner.run_portfolio_management(user_id, action, **kwargs)


async def run_critical_thinking_analysis(symbol: str, company_name: str = "") -> Dict[str, Any]:
    """运行批判性思维分析"""
    runner = get_workflow_runner()
    return await runner.run_critical_thinking_analysis(symbol, company_name)


if __name__ == "__main__":
    # 测试NeMo工作流运行器
    async def test_workflow_runner():
        print("=== NeMo Workflow Runner 测试 ===")
        
        runner = get_workflow_runner()
        
        print(f"可用工作流: {runner.get_available_workflows()}")
        print(f"可用工具: {runner.get_available_tools()}")
        
        # 测试基础分析
        print("\n📊 测试基础投资分析:")
        result = await run_basic_investment_analysis("688256", "寒武纪-U")
        print(f"工作流类型: {result.get('workflow_type', 'unknown')}")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试深度研究
        print("\n🔍 测试深度研究分析:")
        result = await run_deep_research_analysis("688256", "寒武纪-U")
        print(f"工作流类型: {result.get('workflow_type', 'unknown')}")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试投资组合管理
        print("\n💼 测试投资组合管理:")
        result = await run_portfolio_management("test_user", "create", portfolio_name="Test Portfolio")
        print(f"工作流类型: {result.get('workflow_type', 'unknown')}")
        print(f"状态: {result.get('status', 'unknown')}")
        
        # 测试批判性思维分析
        print("\n🧠 测试批判性思维分析:")
        result = await run_critical_thinking_analysis("688256", "寒武纪-U")
        print(f"工作流类型: {result.get('workflow_type', 'unknown')}")
        print(f"状态: {result.get('status', 'unknown')}")
    
    # 运行测试
    asyncio.run(test_workflow_runner())
