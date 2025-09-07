#!/bin/bash

echo "🚀 启动 NVIDIA NeMo Agent Toolkit Investment Agent"
echo "=================================================="

# 获取项目根目录
PROJECT_ROOT=$(pwd)
NEMO_DIR="$PROJECT_ROOT/../NeMo-Agent-Toolkit"

# 检查NeMo Agent Toolkit是否已安装
if [ ! -d "$NEMO_DIR" ]; then
    echo "❌ NVIDIA NeMo Agent Toolkit 未找到"
    echo "请先运行 ../install.sh 安装 NeMo Agent Toolkit"
    exit 1
fi

# 设置环境变量
echo "⚙️  设置环境变量..."
export TAVILY_API_KEY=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
export DASHSCOPE_API_KEY=sk-f56610e3a8904dfb90a098c700d3f284

# 进入NeMo目录并激活虚拟环境
echo "📦 激活NeMo虚拟环境..."
cd "$NEMO_DIR"
source .venv/bin/activate

# 检查nat命令是否可用
if ! command -v nat &> /dev/null; then
    echo "❌ nat 命令不可用"
    echo "请确保 NeMo Agent Toolkit 已正确安装"
    exit 1
fi

echo "✅ NeMo Agent Toolkit 环境准备完成"

# 返回investment_demo目录
cd "$PROJECT_ROOT"

# 启动investment agent服务
echo "🎯 启动 Investment Agent 服务..."
echo "使用配置: configs/nemo_correct_config.yml"
echo "使用LLM: 百炼API (qwen-plus)"
echo "使用工具: 内置工具 (current_datetime, tavily_search)"
echo ""

# 使用nat serve启动investment agent
nat serve \
    --config_file configs/nemo_correct_config.yml \
    --host 0.0.0.0 \
    --port 8000

echo ""
echo "✅ Investment Agent 服务已启动"
echo "🌐 访问地址: http://localhost:8000"
echo "📚 API文档: http://localhost:8000/docs"
echo "🛑 停止服务: 按 Ctrl+C"
