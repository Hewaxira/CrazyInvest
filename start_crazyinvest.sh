#!/bin/bash

# CrazyInvest 启动脚本
# AI驱动的智能投资组合分析系统

echo "🚀 启动 CrazyInvest - AI驱动的智能投资组合分析系统"
echo "=================================================="

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装Python3"
    exit 1
fi

# 检查依赖
echo "📦 检查依赖包..."
if ! python3 -c "import fastapi, uvicorn, httpx" &> /dev/null; then
    echo "⚠️  缺少依赖包，正在安装..."
    pip3 install -r requirements.txt
fi

# 设置环境变量提示
echo "🔧 环境变量配置提示："
echo "   export BAILIAN_API_KEY='your_bailian_api_key'"
echo "   export TAVILY_API_KEY='your_tavily_api_key'"
echo ""

# 进入项目目录
cd investment_demo

# 启动服务
echo "🌐 启动Web服务..."
echo "   访问地址: http://localhost:8000/portfolio_demo.html"
echo "   按 Ctrl+C 停止服务"
echo ""

python3 main.py
