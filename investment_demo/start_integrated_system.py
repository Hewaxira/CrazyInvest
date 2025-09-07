#!/usr/bin/env python3
"""
集成投资分析系统启动脚本
整合专业分析工具和之前的investment agent功能
"""

import uvicorn
import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

if __name__ == "__main__":
    print("🚀 启动集成投资分析系统...")
    print("=" * 60)
    print("📊 集成投资分析平台 v2.0")
    print("🤖 AI驱动的全球投资分析")
    print("=" * 60)
    print()
    print("🌐 系统访问地址:")
    print("  • 主页: http://localhost:8000")
    print("  • API文档: http://localhost:8000/docs")
    print("  • 健康检查: http://localhost:8000/health")
    print("  • 演示功能: http://localhost:8000/demo")
    print()
    print("📈 主要功能:")
    print("  • 专业投资分析 (A股、港股、美股)")
    print("  • 投资组合管理")
    print("  • 情感分析")
    print("  • MCP工具集成")
    print("  • 实时市场数据")
    print()
    print("🎯 演示股票:")
    print("  • 寒武纪-U(688256) - A股科创板")
    print("  • 平安银行(000001) - A股主板")
    print("  • 腾讯控股(00700) - 港股")
    print("  • 苹果公司(AAPL) - 美股")
    print()
    print("📝 API端点示例:")
    print("  • GET /comprehensive-analysis/688256")
    print("  • GET /professional-analysis/AAPL")
    print("  • GET /market-data/00700")
    print("  • GET /sentiment-data/000001")
    print("  • GET /news-data/688256")
    print("  • POST /portfolio")
    print("  • GET /portfolio/{user_id}")
    print("  • PUT /portfolio/{user_id}")
    print("  • POST /sentiment-analysis")
    print()
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        uvicorn.run(
            "investment_demo.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        sys.exit(1)
