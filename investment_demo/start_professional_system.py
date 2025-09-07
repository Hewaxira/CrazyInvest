#!/usr/bin/env python3
"""
专业投资分析系统启动脚本
集成A股、港股、美股分析功能
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from investment_demo.tools.comprehensive_analysis import comprehensive_investment_analysis
from investment_demo.tools.mcp_stock_tools import get_stock_hist, get_stock_comments, get_stock_notices


def main():
    """主函数"""
    print("🚀 专业投资分析系统")
    print("=" * 50)
    print("支持A股、港股、美股等全球市场分析")
    print("=" * 50)
    
    while True:
        print("\n📊 请选择分析类型:")
        print("1. 综合投资分析")
        print("2. 历史数据查询")
        print("3. 投资者评论分析")
        print("4. 公司公告分析")
        print("5. 退出系统")
        
        choice = input("\n请输入选择 (1-5): ").strip()
        
        if choice == "1":
            symbol = input("请输入股票代码: ").strip()
            company_name = input("请输入公司名称 (可选): ").strip()
            
            if symbol:
                print(f"\n🔍 正在分析 {symbol}...")
                try:
                    result = comprehensive_investment_analysis(symbol, company_name)
                    print(result)
                except Exception as e:
                    print(f"❌ 分析失败: {e}")
            else:
                print("❌ 请输入有效的股票代码")
        
        elif choice == "2":
            symbol = input("请输入股票代码: ").strip()
            if symbol:
                print(f"\n📈 正在获取 {symbol} 历史数据...")
                try:
                    result = get_stock_hist(symbol)
                    print(result)
                except Exception as e:
                    print(f"❌ 获取失败: {e}")
            else:
                print("❌ 请输入有效的股票代码")
        
        elif choice == "3":
            symbol = input("请输入股票代码: ").strip()
            if symbol:
                print(f"\n💬 正在获取 {symbol} 投资者评论...")
                try:
                    result = get_stock_comments(symbol)
                    print(result)
                except Exception as e:
                    print(f"❌ 获取失败: {e}")
            else:
                print("❌ 请输入有效的股票代码")
        
        elif choice == "4":
            symbol = input("请输入股票代码: ").strip()
            if symbol:
                print(f"\n📢 正在获取 {symbol} 公司公告...")
                try:
                    result = get_stock_notices(symbol)
                    print(result)
                except Exception as e:
                    print(f"❌ 获取失败: {e}")
            else:
                print("❌ 请输入有效的股票代码")
        
        elif choice == "5":
            print("👋 感谢使用专业投资分析系统！")
            break
        
        else:
            print("❌ 无效选择，请重新输入")


def demo_analysis():
    """演示分析功能"""
    print("🎯 演示分析功能")
    print("=" * 50)
    
    # 演示股票列表
    demo_stocks = [
        ("688256", "寒武纪-U", "A股"),
        ("000001", "平安银行", "A股"),
        ("00700", "腾讯控股", "港股"),
        ("AAPL", "苹果公司", "美股")
    ]
    
    for symbol, name, market in demo_stocks:
        print(f"\n📊 演示分析: {name}({symbol}) - {market}")
        print("-" * 40)
        
        try:
            # 获取历史数据
            print("📈 历史数据:")
            hist_result = get_stock_hist(symbol)
            print(hist_result[:200] + "..." if len(hist_result) > 200 else hist_result)
            
            # 获取评论
            print("\n💬 投资者评论:")
            comments_result = get_stock_comments(symbol)
            print(comments_result[:200] + "..." if len(comments_result) > 200 else comments_result)
            
            # 获取公告
            print("\n📢 公司公告:")
            notices_result = get_stock_notices(symbol)
            print(notices_result[:200] + "..." if len(notices_result) > 200 else notices_result)
            
        except Exception as e:
            print(f"❌ 演示失败: {e}")
        
        print("\n" + "=" * 50)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_analysis()
    else:
        main()
