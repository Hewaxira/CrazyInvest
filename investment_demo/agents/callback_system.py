"""
回调系统 - 参考adk_base-main的回调机制，提升监控和调试能力
"""

import asyncio
import logging
from typing import Dict, Any, List, Optional, Callable, Union
from datetime import datetime
import json
import time

logger = logging.getLogger(__name__)


class CallbackContext:
    """回调上下文 - 参考adk_base-main的CallbackContext"""
    
    def __init__(self, agent_name: str, state: Dict[str, Any] = None):
        self.agent_name = agent_name
        self.state = state or {}
        self.start_time = datetime.now()
        self.metadata = {}
    
    def get_duration(self) -> float:
        """获取执行时长"""
        return (datetime.now() - self.start_time).total_seconds()
    
    def add_metadata(self, key: str, value: Any):
        """添加元数据"""
        self.metadata[key] = value
    
    def get_metadata(self, key: str, default: Any = None) -> Any:
        """获取元数据"""
        return self.metadata.get(key, default)


class CallbackManager:
    """回调管理器 - 参考adk_base-main的回调系统"""
    
    def __init__(self):
        self.before_agent_callbacks: List[Callable] = []
        self.after_agent_callbacks: List[Callable] = []
        self.before_model_callbacks: List[Callable] = []
        self.after_model_callbacks: List[Callable] = []
        self.error_callbacks: List[Callable] = []
        
        # 回调执行统计
        self.callback_stats = {
            "before_agent": 0,
            "after_agent": 0,
            "before_model": 0,
            "after_model": 0,
            "error": 0
        }
    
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
    
    def add_error_callback(self, callback: Callable):
        """添加错误回调"""
        self.error_callbacks.append(callback)
    
    async def execute_before_agent_callbacks(self, context: CallbackContext) -> Optional[Any]:
        """执行智能体执行前回调"""
        for callback in self.before_agent_callbacks:
            try:
                result = await callback(context)
                if result is not None:
                    return result
                self.callback_stats["before_agent"] += 1
            except Exception as e:
                logger.error(f"Before agent callback failed: {e}")
                await self._execute_error_callbacks(context, e)
    
    async def execute_after_agent_callbacks(self, context: CallbackContext, result: Any = None) -> Optional[Any]:
        """执行智能体执行后回调"""
        context.add_metadata("result", result)
        context.add_metadata("duration", context.get_duration())
        
        for callback in self.after_agent_callbacks:
            try:
                callback_result = await callback(context)
                if callback_result is not None:
                    return callback_result
                self.callback_stats["after_agent"] += 1
            except Exception as e:
                logger.error(f"After agent callback failed: {e}")
                await self._execute_error_callbacks(context, e)
    
    async def execute_before_model_callbacks(self, context: CallbackContext, request: Dict[str, Any]) -> Optional[Any]:
        """执行模型调用前回调"""
        context.add_metadata("request", request)
        
        for callback in self.before_model_callbacks:
            try:
                result = await callback(context, request)
                if result is not None:
                    return result
                self.callback_stats["before_model"] += 1
            except Exception as e:
                logger.error(f"Before model callback failed: {e}")
                await self._execute_error_callbacks(context, e)
    
    async def execute_after_model_callbacks(self, context: CallbackContext, response: Dict[str, Any]) -> Optional[Any]:
        """执行模型调用后回调"""
        context.add_metadata("response", response)
        
        for callback in self.after_model_callbacks:
            try:
                result = await callback(context, response)
                if result is not None:
                    return result
                self.callback_stats["after_model"] += 1
            except Exception as e:
                logger.error(f"After model callback failed: {e}")
                await self._execute_error_callbacks(context, e)
    
    async def _execute_error_callbacks(self, context: CallbackContext, error: Exception):
        """执行错误回调"""
        context.add_metadata("error", str(error))
        context.add_metadata("error_type", type(error).__name__)
        
        for callback in self.error_callbacks:
            try:
                await callback(context, error)
                self.callback_stats["error"] += 1
            except Exception as e:
                logger.error(f"Error callback failed: {e}")
    
    def get_stats(self) -> Dict[str, Any]:
        """获取回调统计信息"""
        return {
            "callback_stats": self.callback_stats.copy(),
            "total_callbacks": sum(self.callback_stats.values()),
            "callback_counts": {
                "before_agent": len(self.before_agent_callbacks),
                "after_agent": len(self.after_agent_callbacks),
                "before_model": len(self.before_model_callbacks),
                "after_model": len(self.after_model_callbacks),
                "error": len(self.error_callbacks)
            }
        }


# 示例回调函数 - 参考adk_base-main的回调实现

async def before_agent_callback(context: CallbackContext) -> Optional[Any]:
    """智能体执行前回调 - 参考adk_base-main的before_agent_callback"""
    timestamp = datetime.now()
    context.state["request_start_time"] = timestamp
    
    logger.info(f"[BEFORE_CALLBACK] Starting agent execution: {context.agent_name}")
    logger.info(f"[BEFORE_CALLBACK] Agent state: {context.state}")
    
    # 可以在这里添加状态初始化逻辑
    if "portfolio" not in context.state:
        context.state["portfolio"] = {}
    
    if "execution_count" not in context.state:
        context.state["execution_count"] = 0
    
    context.state["execution_count"] += 1
    
    return None


async def after_agent_callback(context: CallbackContext) -> Optional[Any]:
    """智能体执行后回调 - 参考adk_base-main的after_agent_callback"""
    duration = context.get_duration()
    result = context.get_metadata("result")
    
    logger.info(f"[AFTER_CALLBACK] Agent execution completed: {context.agent_name}")
    logger.info(f"[AFTER_CALLBACK] Duration: {duration:.2f} seconds")
    logger.info(f"[AFTER_CALLBACK] Execution count: {context.state.get('execution_count', 0)}")
    
    if result:
        logger.info(f"[AFTER_CALLBACK] Result status: {result.get('status', 'unknown')}")
    
    # 可以在这里添加结果处理逻辑
    context.state["last_execution_time"] = datetime.now().isoformat()
    context.state["last_execution_duration"] = duration
    
    return None


async def before_model_callback(context: CallbackContext, request: Dict[str, Any]) -> Optional[Any]:
    """模型调用前回调 - 参考adk_base-main的before_model_cb"""
    logger.info(f"[BEFORE_MODEL_CALLBACK] Model call for agent: {context.agent_name}")
    
    # 记录请求信息
    if "messages" in request:
        logger.info(f"[BEFORE_MODEL_CALLBACK] Request messages count: {len(request['messages'])}")
        for i, message in enumerate(request["messages"]):
            logger.debug(f"[BEFORE_MODEL_CALLBACK] Message {i}: {message.get('role', 'unknown')}")
    
    # 可以在这里添加请求验证或修改逻辑
    context.add_metadata("request_size", len(str(request)))
    
    return None


async def after_model_callback(context: CallbackContext, response: Dict[str, Any]) -> Optional[Any]:
    """模型调用后回调 - 参考adk_base-main的after_model_cb"""
    logger.info(f"[AFTER_MODEL_CALLBACK] Model call completed for agent: {context.agent_name}")
    
    # 记录响应信息
    if "content" in response:
        content = response["content"]
        if isinstance(content, str):
            logger.info(f"[AFTER_MODEL_CALLBACK] Response length: {len(content)} characters")
        elif isinstance(content, dict) and "parts" in content:
            logger.info(f"[AFTER_MODEL_CALLBACK] Response parts count: {len(content['parts'])}")
    
    # 可以在这里添加响应处理逻辑
    context.add_metadata("response_size", len(str(response)))
    
    return None


async def error_callback(context: CallbackContext, error: Exception) -> None:
    """错误回调"""
    logger.error(f"[ERROR_CALLBACK] Error in agent {context.agent_name}: {error}")
    logger.error(f"[ERROR_CALLBACK] Error type: {type(error).__name__}")
    logger.error(f"[ERROR_CALLBACK] Agent state: {context.state}")
    
    # 可以在这里添加错误处理逻辑，如发送告警、记录到数据库等
    context.state["last_error"] = {
        "error": str(error),
        "error_type": type(error).__name__,
        "timestamp": datetime.now().isoformat()
    }


# 高级回调函数

async def performance_monitoring_callback(context: CallbackContext) -> Optional[Any]:
    """性能监控回调"""
    duration = context.get_duration()
    
    # 性能阈值检查
    if duration > 10.0:  # 超过10秒
        logger.warning(f"[PERFORMANCE] Agent {context.agent_name} execution time: {duration:.2f}s (slow)")
    elif duration > 5.0:  # 超过5秒
        logger.info(f"[PERFORMANCE] Agent {context.agent_name} execution time: {duration:.2f}s (moderate)")
    else:
        logger.debug(f"[PERFORMANCE] Agent {context.agent_name} execution time: {duration:.2f}s (fast)")
    
    # 记录性能指标
    context.add_metadata("performance_rating", 
                        "slow" if duration > 10.0 else "moderate" if duration > 5.0 else "fast")
    
    return None


async def state_management_callback(context: CallbackContext) -> Optional[Any]:
    """状态管理回调"""
    # 清理过期的状态数据
    current_time = datetime.now()
    
    # 移除超过1小时的状态数据
    if "state_history" in context.state:
        state_history = context.state["state_history"]
        cutoff_time = current_time.timestamp() - 3600  # 1小时前
        
        context.state["state_history"] = [
            entry for entry in state_history
            if entry.get("timestamp", 0) > cutoff_time
        ]
    
    # 添加当前状态到历史记录
    if "state_history" not in context.state:
        context.state["state_history"] = []
    
    context.state["state_history"].append({
        "timestamp": current_time.timestamp(),
        "agent_name": context.agent_name,
        "state_snapshot": context.state.copy()
    })
    
    return None


async def logging_callback(context: CallbackContext) -> Optional[Any]:
    """日志记录回调"""
    # 记录详细的执行信息
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "agent_name": context.agent_name,
        "duration": context.get_duration(),
        "state": context.state,
        "metadata": context.metadata
    }
    
    # 可以在这里将日志写入文件或发送到日志系统
    logger.info(f"[LOGGING] Agent execution log: {json.dumps(log_entry, indent=2)}")
    
    return None


# 回调工厂函数

def create_default_callback_manager() -> CallbackManager:
    """创建默认的回调管理器"""
    manager = CallbackManager()
    
    # 添加默认回调
    manager.add_before_agent_callback(before_agent_callback)
    manager.add_after_agent_callback(after_agent_callback)
    manager.add_before_model_callback(before_model_callback)
    manager.add_after_model_callback(after_model_callback)
    manager.add_error_callback(error_callback)
    
    return manager


def create_advanced_callback_manager() -> CallbackManager:
    """创建高级回调管理器"""
    manager = create_default_callback_manager()
    
    # 添加高级回调
    manager.add_after_agent_callback(performance_monitoring_callback)
    manager.add_after_agent_callback(state_management_callback)
    manager.add_after_agent_callback(logging_callback)
    
    return manager


if __name__ == "__main__":
    # 测试回调系统
    async def test_callback_system():
        print("=== Callback System 测试 ===")
        
        # 创建回调管理器
        manager = create_advanced_callback_manager()
        
        # 创建测试上下文
        context = CallbackContext("test_agent", {"test": "data"})
        
        # 测试智能体执行前回调
        print("测试智能体执行前回调...")
        await manager.execute_before_agent_callbacks(context)
        
        # 模拟一些处理时间
        await asyncio.sleep(0.1)
        
        # 测试模型调用前回调
        print("测试模型调用前回调...")
        request = {"messages": [{"role": "user", "content": "test message"}]}
        await manager.execute_before_model_callbacks(context, request)
        
        # 测试模型调用后回调
        print("测试模型调用后回调...")
        response = {"content": "test response"}
        await manager.execute_after_model_callbacks(context, response)
        
        # 测试智能体执行后回调
        print("测试智能体执行后回调...")
        result = {"status": "success", "data": "test result"}
        await manager.execute_after_agent_callbacks(context, result)
        
        # 显示统计信息
        stats = manager.get_stats()
        print(f"回调统计信息: {json.dumps(stats, indent=2)}")
        
        # 显示上下文状态
        print(f"上下文状态: {context.state}")
        print(f"上下文元数据: {context.metadata}")
    
    asyncio.run(test_callback_system())
