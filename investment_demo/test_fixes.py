#!/usr/bin/env python3
"""
测试修复后的功能
"""

import asyncio
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from investment_demo.agents.nemo_critical_thinking_agent import nemo_critical_thinking_analysis

async def test_critical_thinking():
    """测试批判性思维分析"""
    print("=== 测试批判性思维分析 ===")
    
    # 测试数据
    test_data = {
        "symbol": "688256",
        "company_name": "寒武纪-U",
        "market_analysis": {"status": "success", "data": "mock_market_data"},
        "sentiment_analysis": {"status": "success", "data": "mock_sentiment_data"},
        "news_analysis": {"status": "success", "data": "mock_news_data"}
    }
    
    try:
        result = await nemo_critical_thinking_analysis(test_data)
        print(f"✅ 批判性思维分析成功")
        print(f"状态: {result.get('status', 'unknown')}")
        print(f"辩论轮数: {result.get('total_rounds', 0)}")
        
        if result.get('status') == 'success':
            final_conclusion = result.get('final_conclusion', {})
            print(f"最终建议: {final_conclusion.get('recommendation', 'unknown')}")
            print(f"风险等级: {final_conclusion.get('risk_level', 'unknown')}")
            
            # 检查辩论历史
            debate_history = result.get('debate_history', [])
            if debate_history:
                print(f"辩论历史长度: {len(debate_history)}")
                for i, round_data in enumerate(debate_history[:2]):  # 只显示前两轮
                    print(f"第{i+1}轮:")
                    aggressive = round_data.get('aggressive_analysis', {})
                    conservative = round_data.get('conservative_analysis', {})
                    print(f"  激进型状态: {aggressive.get('status', 'unknown')}")
                    print(f"  保守型状态: {conservative.get('status', 'unknown')}")
        else:
            print(f"❌ 分析失败: {result.get('error', '未知错误')}")
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

async def test_string_input():
    """测试字符串输入"""
    print("\n=== 测试字符串输入 ===")
    
    try:
        # 测试字符串输入
        result = await nemo_critical_thinking_analysis("688256")
        print(f"✅ 字符串输入测试成功")
        print(f"状态: {result.get('status', 'unknown')}")
    except Exception as e:
        print(f"❌ 字符串输入测试失败: {e}")

if __name__ == "__main__":
    asyncio.run(test_critical_thinking())
    asyncio.run(test_string_input())
