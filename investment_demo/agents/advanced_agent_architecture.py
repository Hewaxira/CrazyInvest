"""
高级智能体架构 - 参考adk_base-main的ParallelAgent、SequentialAgent和LoopAgent
"""

import asyncio
import logging
from typing import Dict, Any, List, Optional, Callable, Union
from datetime import datetime
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class AgentBase(ABC):
    """智能体基类"""
    
    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description
        self.status = "idle"
        self.last_execution_time = None
        self.execution_count = 0
    
    @abstractmethod
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行智能体任务"""
        pass
    
    def get_status(self) -> Dict[str, Any]:
        """获取智能体状态"""
        return {
            "name": self.name,
            "description": self.description,
            "status": self.status,
            "last_execution_time": self.last_execution_time,
            "execution_count": self.execution_count
        }


class ParallelAgent(AgentBase):
    """并行智能体 - 参考adk_base-main的ParallelAgent"""
    
    def __init__(self, name: str, sub_agents: List[AgentBase], description: str = ""):
        super().__init__(name, description)
        self.sub_agents = sub_agents
        self.max_concurrent = len(sub_agents)
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """并行执行所有子智能体"""
        logger.info(f"Starting parallel execution of {len(self.sub_agents)} agents")
        self.status = "running"
        start_time = datetime.now()
        
        try:
            # 创建并行任务
            tasks = []
            for agent in self.sub_agents:
                task = asyncio.create_task(agent.execute(input_data))
                tasks.append(task)
            
            # 等待所有任务完成
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # 处理结果
            agent_results = {}
            for i, (agent, result) in enumerate(zip(self.sub_agents, results)):
                if isinstance(result, Exception):
                    agent_results[agent.name] = {
                        "status": "failed",
                        "error": str(result)
                    }
                else:
                    agent_results[agent.name] = result
            
            execution_time = (datetime.now() - start_time).total_seconds()
            
            self.status = "completed"
            self.last_execution_time = datetime.now()
            self.execution_count += 1
            
            return {
                "agent_type": "parallel",
                "agent_name": self.name,
                "sub_agents": agent_results,
                "execution_time": execution_time,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            self.status = "failed"
            logger.error(f"Parallel agent execution failed: {e}")
            return {
                "agent_type": "parallel",
                "agent_name": self.name,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }


class SequentialAgent(AgentBase):
    """顺序智能体 - 参考adk_base-main的SequentialAgent"""
    
    def __init__(self, name: str, sub_agents: List[AgentBase], description: str = ""):
        super().__init__(name, description)
        self.sub_agents = sub_agents
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """顺序执行所有子智能体"""
        logger.info(f"Starting sequential execution of {len(self.sub_agents)} agents")
        self.status = "running"
        start_time = datetime.now()
        
        try:
            agent_results = {}
            current_data = input_data.copy()
            
            # 顺序执行每个智能体
            for agent in self.sub_agents:
                logger.info(f"Executing agent: {agent.name}")
                
                # 执行当前智能体
                result = await agent.execute(current_data)
                agent_results[agent.name] = result
                
                # 如果执行失败，停止后续执行
                if result.get("status") == "failed":
                    logger.error(f"Agent {agent.name} failed, stopping sequential execution")
                    break
                
                # 将结果传递给下一个智能体
                current_data.update({
                    f"{agent.name}_result": result
                })
            
            execution_time = (datetime.now() - start_time).total_seconds()
            
            self.status = "completed"
            self.last_execution_time = datetime.now()
            self.execution_count += 1
            
            return {
                "agent_type": "sequential",
                "agent_name": self.name,
                "sub_agents": agent_results,
                "execution_time": execution_time,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            self.status = "failed"
            logger.error(f"Sequential agent execution failed: {e}")
            return {
                "agent_type": "sequential",
                "agent_name": self.name,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }


class LoopAgent(AgentBase):
    """循环智能体 - 参考adk_base-main的LoopAgent"""
    
    def __init__(self, name: str, sub_agents: List[AgentBase], max_iterations: int = 5, description: str = ""):
        super().__init__(name, description)
        self.sub_agents = sub_agents
        self.max_iterations = max_iterations
        self.iteration_history = []
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """循环执行智能体直到满足条件或达到最大迭代次数"""
        logger.info(f"Starting loop execution with max {self.max_iterations} iterations")
        self.status = "running"
        start_time = datetime.now()
        
        try:
            self.iteration_history = []
            current_data = input_data.copy()
            current_post = input_data.get("current_post", "初始分析")
            
            for iteration in range(1, self.max_iterations + 1):
                logger.info(f"Loop iteration {iteration}/{self.max_iterations}")
                
                iteration_results = {}
                
                # 执行所有子智能体
                for agent in self.sub_agents:
                    # 添加当前状态到输入数据
                    agent_input = current_data.copy()
                    agent_input["current_post"] = current_post
                    agent_input["iteration"] = iteration
                    
                    result = await agent.execute(agent_input)
                    iteration_results[agent.name] = result
                
                # 记录迭代历史
                iteration_record = {
                    "iteration": iteration,
                    "current_post": current_post,
                    "results": iteration_results,
                    "timestamp": datetime.now().isoformat()
                }
                self.iteration_history.append(iteration_record)
                
                # 更新当前状态
                current_post = f"第{iteration}轮分析结果"
                
                # 检查是否应该提前结束循环
                if self._should_terminate_early(iteration_results):
                    logger.info(f"Early termination at iteration {iteration}")
                    break
            
            execution_time = (datetime.now() - start_time).total_seconds()
            
            self.status = "completed"
            self.last_execution_time = datetime.now()
            self.execution_count += 1
            
            return {
                "agent_type": "loop",
                "agent_name": self.name,
                "max_iterations": self.max_iterations,
                "actual_iterations": len(self.iteration_history),
                "iteration_history": self.iteration_history,
                "execution_time": execution_time,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            self.status = "failed"
            logger.error(f"Loop agent execution failed: {e}")
            return {
                "agent_type": "loop",
                "agent_name": self.name,
                "error": str(e),
                "status": "failed",
                "timestamp": datetime.now().isoformat()
            }
    
    def _should_terminate_early(self, iteration_results: Dict[str, Any]) -> bool:
        """判断是否应该提前结束循环"""
        # 简单的终止条件：如果所有智能体都成功且结果稳定
        all_success = all(
            result.get("status") == "success" 
            for result in iteration_results.values()
        )
        
        # 可以添加更复杂的终止条件
        # 例如：结果收敛、达到特定阈值等
        
        return all_success and len(self.iteration_history) >= 2


class CallbackManager:
    """回调管理器 - 参考adk_base-main的回调系统"""
    
    def __init__(self):
        self.before_agent_callbacks: List[Callable] = []
        self.after_agent_callbacks: List[Callable] = []
        self.before_model_callbacks: List[Callable] = []
        self.after_model_callbacks: List[Callable] = []
    
    def add_before_agent_callback(self, callback: Callable):
        """添加智能体执行前回调"""
        self.before_agent_callbacks.append(callback)
    
    def add_after_agent_callback(self, callback: Callable):
        """添加智能体执行后回调"""
        self.after_agent_callbacks.append(callback)
    
    def add_before_model_callback(self, callback: Callable):
        """添加模型调用前回调"""
        self.before_model_callbacks.append(callback)
    
    def add_after_model_callback(self, callback: Callable):
        """添加模型调用后回调"""
        self.after_model_callbacks.append(callback)
    
    async def execute_before_agent_callbacks(self, context: Dict[str, Any]):
        """执行智能体执行前回调"""
        for callback in self.before_agent_callbacks:
            try:
                await callback(context)
            except Exception as e:
                logger.error(f"Before agent callback failed: {e}")
    
    async def execute_after_agent_callbacks(self, context: Dict[str, Any]):
        """执行智能体执行后回调"""
        for callback in self.after_agent_callbacks:
            try:
                await callback(context)
            except Exception as e:
                logger.error(f"After agent callback failed: {e}")
    
    async def execute_before_model_callbacks(self, context: Dict[str, Any]):
        """执行模型调用前回调"""
        for callback in self.before_model_callbacks:
            try:
                await callback(context)
            except Exception as e:
                logger.error(f"Before model callback failed: {e}")
    
    async def execute_after_model_callbacks(self, context: Dict[str, Any]):
        """执行模型调用后回调"""
        for callback in self.after_model_callbacks:
            try:
                await callback(context)
            except Exception as e:
                logger.error(f"After model callback failed: {e}")


# 示例回调函数
async def before_agent_callback(context: Dict[str, Any]):
    """智能体执行前回调示例"""
    context["request_start_time"] = datetime.now()
    logger.info(f"[BEFORE_CALLBACK] Starting agent execution: {context.get('agent_name', 'unknown')}")

async def after_agent_callback(context: Dict[str, Any]):
    """智能体执行后回调示例"""
    start_time = context.get("request_start_time")
    if start_time:
        duration = (datetime.now() - start_time).total_seconds()
        logger.info(f"[AFTER_CALLBACK] Agent execution completed in {duration:.2f} seconds")

async def before_model_callback(context: Dict[str, Any]):
    """模型调用前回调示例"""
    logger.info(f"[BEFORE_MODEL_CALLBACK] Model call for agent: {context.get('agent_name', 'unknown')}")

async def after_model_callback(context: Dict[str, Any]):
    """模型调用后回调示例"""
    logger.info(f"[AFTER_MODEL_CALLBACK] Model call completed for agent: {context.get('agent_name', 'unknown')}")


if __name__ == "__main__":
    # 测试高级智能体架构
    async def test_advanced_architecture():
        print("=== Advanced Agent Architecture 测试 ===")
        
        # 创建示例智能体
        class MockAgent(AgentBase):
            def __init__(self, name: str, delay: float = 0.1):
                super().__init__(name)
                self.delay = delay
            
            async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
                await asyncio.sleep(self.delay)
                return {
                    "agent_name": self.name,
                    "status": "success",
                    "result": f"Mock result from {self.name}",
                    "timestamp": datetime.now().isoformat()
                }
        
        # 测试并行智能体
        parallel_agent = ParallelAgent(
            "parallel_test",
            [MockAgent("agent1", 0.1), MockAgent("agent2", 0.2), MockAgent("agent3", 0.1)],
            "并行测试智能体"
        )
        
        result = await parallel_agent.execute({"test": "data"})
        print(f"并行智能体执行结果: {result['status']}")
        print(f"执行时间: {result['execution_time']:.2f}秒")
        
        # 测试顺序智能体
        sequential_agent = SequentialAgent(
            "sequential_test",
            [MockAgent("step1", 0.1), MockAgent("step2", 0.1), MockAgent("step3", 0.1)],
            "顺序测试智能体"
        )
        
        result = await sequential_agent.execute({"test": "data"})
        print(f"顺序智能体执行结果: {result['status']}")
        print(f"执行时间: {result['execution_time']:.2f}秒")
        
        # 测试循环智能体
        loop_agent = LoopAgent(
            "loop_test",
            [MockAgent("debate1", 0.1), MockAgent("debate2", 0.1)],
            max_iterations=3,
            description="循环测试智能体"
        )
        
        result = await loop_agent.execute({"test": "data"})
        print(f"循环智能体执行结果: {result['status']}")
        print(f"实际迭代次数: {result['actual_iterations']}")
        print(f"执行时间: {result['execution_time']:.2f}秒")
    
    asyncio.run(test_advanced_architecture())
