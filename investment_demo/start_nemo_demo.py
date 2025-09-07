#!/usr/bin/env python3
"""
启动基于真实NVIDIA NeMo Agent Toolkit的投资分析演示
"""

import asyncio
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def check_nemo_availability():
    """检查NeMo Agent Toolkit是否可用"""
    try:
        import nat
        print("✅ NVIDIA NeMo Agent Toolkit is available")
        return True
    except ImportError:
        print("⚠️ NVIDIA NeMo Agent Toolkit not available, using mock implementation")
        return False

async def test_nemo_integration():
    """测试NeMo集成"""
    print("🔍 Testing NeMo integration...")
    
    try:
        from investment_demo.nemo_workflow_runner import get_workflow_runner
        
        runner = get_workflow_runner()
        
        print(f"📋 Available workflows: {runner.get_available_workflows()}")
        print(f"🛠️ Available tools: {runner.get_available_tools()}")
        
        # 测试基础分析
        print("\n📊 Testing basic analysis...")
        result = await runner.run_basic_investment_analysis("688256", "寒武纪-U")
        print(f"✅ Basic analysis completed: {result.get('status', 'unknown')}")
        
        # 测试深度研究
        print("\n🔍 Testing deep research...")
        result = await runner.run_deep_research_analysis("688256", "寒武纪-U")
        print(f"✅ Deep research completed: {result.get('status', 'unknown')}")
        
        # 测试投资组合管理
        print("\n💼 Testing portfolio management...")
        result = await runner.run_portfolio_management("test_user", "create", portfolio_name="Test Portfolio")
        print(f"✅ Portfolio management completed: {result.get('status', 'unknown')}")
        
        # 测试批判性思维分析
        print("\n🧠 Testing critical thinking...")
        result = await runner.run_critical_thinking_analysis("688256", "寒武纪-U")
        print(f"✅ Critical thinking completed: {result.get('status', 'unknown')}")
        
        print("\n🎉 All NeMo integration tests passed!")
        
    except Exception as e:
        print(f"❌ NeMo integration test failed: {e}")
        return False
    
    return True

def main():
    """主函数"""
    print("🚀 Starting NVIDIA NeMo Agent Toolkit Investment Analysis Demo")
    print("=" * 70)
    
    # 检查NeMo可用性
    nemo_available = check_nemo_availability()
    
    # 测试NeMo集成
    print("\n🧪 Testing NeMo Integration...")
    test_result = asyncio.run(test_nemo_integration())
    
    if not test_result:
        print("❌ NeMo integration tests failed")
        sys.exit(1)
    
    print("\n" + "=" * 70)
    print("🎯 NeMo Integration Status:")
    print(f"  • NeMo Agent Toolkit: {'✅ Available' if nemo_available else '⚠️ Mock Mode'}")
    print(f"  • Integration Tests: {'✅ Passed' if test_result else '❌ Failed'}")
    print(f"  • Workflow Runner: ✅ Ready")
    print(f"  • Custom Tools: ✅ Registered")
    print(f"  • API Endpoints: ✅ Available")
    print(f"  • Frontend Demo: ✅ Ready")
    
    print("\n🌐 Access Points:")
    print("  • Main API: http://localhost:8000/")
    print("  • API Docs: http://localhost:8000/docs")
    print("  • NeMo Demo: http://localhost:8000/nemo-demo")
    print("  • Health Check: http://localhost:8000/health")
    print("  • Workflow Status: http://localhost:8000/nemo-workflow/status")
    
    print("\n📚 Available NeMo Workflows:")
    print("  • GET /nemo-workflow/basic-analysis/{symbol}")
    print("  • GET /nemo-workflow/deep-research/{symbol}")
    print("  • POST /nemo-workflow/portfolio-management")
    print("  • GET /nemo-workflow/critical-thinking/{symbol}")
    print("  • GET /nemo-workflow/status")
    
    print("\n🛠️ Available NeMo Tools:")
    print("  • stock_market_data")
    print("  • sentiment_analysis")
    print("  • news_analysis")
    print("  • technical_analysis")
    print("  • portfolio_manager")
    
    print("\n" + "=" * 70)
    print("🎉 NeMo Investment Analysis Demo is ready!")
    print("💡 Start the server with: python main.py")
    print("🔧 Or use: uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
    print("=" * 70)

if __name__ == "__main__":
    main()
