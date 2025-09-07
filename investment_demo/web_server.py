"""
投资分析系统Web服务器
提供前端页面和API接口
"""

import os
import asyncio
import json
from datetime import datetime
from typing import Dict, Any
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# 导入我们的分析工具
from tools.adk_nemo_tools import adk_portfolio_analysis_tool
from portfolio_analysis_report import generate_portfolio_report

app = FastAPI(
    title="投资分析智能体系统",
    description="基于Google ADK + NeMo Agent Toolkit的专业投资分析平台",
    version="1.0.0"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def read_index():
    """提供前端页面"""
    return FileResponse("static/index.html")


@app.post("/api/adk-analysis")
async def adk_analysis(request: Request):
    """ADK风格分析API"""
    try:
        data = await request.json()
        symbols = data.get("symbols", "")
        analysis_type = data.get("analysisType", "comprehensive")
        
        if not symbols:
            raise HTTPException(status_code=400, detail="股票代码不能为空")
        
        # 调用ADK分析工具
        result = await adk_portfolio_analysis_tool(symbols, analysis_type)
        
        return {
            "success": True,
            "result": result,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")


@app.post("/api/portfolio-report")
async def portfolio_report(request: Request):
    """投资组合报告生成API"""
    try:
        data = await request.json()
        portfolio_data = data.get("portfolioData", "")
        
        if not portfolio_data:
            raise HTTPException(status_code=400, detail="投资组合数据不能为空")
        
        # 生成投资组合报告
        report = generate_portfolio_report(portfolio_data)
        
        return {
            "success": True,
            "report": report,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"报告生成失败: {str(e)}")


@app.get("/api/health")
async def health_check():
    """健康检查API"""
    return {
        "status": "healthy",
        "service": "投资分析智能体系统",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "features": [
            "ADK风格综合分析",
            "技术分析",
            "循环博弈分析", 
            "投资组合报告生成"
        ]
    }


@app.get("/api/examples")
async def get_examples():
    """获取示例数据API"""
    return {
        "stock_symbols": {
            "a_stock": ["688256", "000001", "600000", "002415", "300750"],
            "hk_stock": ["00700", "09988", "03690", "00941", "01299"],
            "us_stock": ["AAPL", "TSLA", "MSFT", "GOOGL", "AMZN"]
        },
        "portfolio_examples": {
            "example1": """symbol,name,num
301296,新巨丰,3500
001333,光华股份,1600
688119,中钢洛耐,8300
000925,众合科技,4400
300507,苏奥传感,4400
000619,海螺新材,5500
301126,达嘉维康,2900
603210,泰鸿万立,1600""",
            "example2": """symbol,name,num
AAPL,苹果,100
TSLA,特斯拉,50
MSFT,微软,80
GOOGL,谷歌,60
AMZN,亚马逊,40"""
        },
        "analysis_types": {
            "comprehensive": "综合分析 - 技术面+情绪面+循环博弈",
            "technical": "技术分析 - K线形态+技术指标",
            "critical_thinking": "循环博弈分析 - 激进型vs保守型辩论",
            "portfolio_report": "投资组合报告 - 完整分析报告"
        }
    }


if __name__ == "__main__":
    print("🚀 启动投资分析智能体系统Web服务器...")
    print("📊 访问地址: http://localhost:8080")
    print("🔧 API文档: http://localhost:8080/docs")
    print("💡 健康检查: http://localhost:8080/api/health")
    
    uvicorn.run(
        "web_server:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level="info"
    )
