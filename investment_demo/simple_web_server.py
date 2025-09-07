"""
简化的投资分析系统Web服务器
"""

import os
import json
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading

# 导入我们的分析工具
from tools.adk_nemo_tools import adk_portfolio_analysis_tool
from portfolio_analysis_report import generate_portfolio_report


class InvestmentAnalysisHandler(BaseHTTPRequestHandler):
    """投资分析HTTP请求处理器"""
    
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/':
            self.serve_index()
        elif parsed_path.path == '/api/health':
            self.serve_health()
        elif parsed_path.path == '/api/examples':
            self.serve_examples()
        else:
            self.send_error(404, "Not Found")
    
    def do_POST(self):
        """处理POST请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/api/adk-analysis':
            self.handle_adk_analysis()
        elif parsed_path.path == '/api/portfolio-report':
            self.handle_portfolio_report()
        else:
            self.send_error(404, "Not Found")
    
    def serve_index(self):
        """提供前端页面"""
        try:
            with open('static/index.html', 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "Frontend not found")
    
    def serve_health(self):
        """健康检查"""
        response = {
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
        
        self.send_json_response(response)
    
    def serve_examples(self):
        """提供示例数据"""
        response = {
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
603210,泰鸿万立,1600"""
            }
        }
        
        self.send_json_response(response)
    
    def handle_adk_analysis(self):
        """处理ADK分析请求"""
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            symbols = data.get("symbols", "")
            analysis_type = data.get("analysisType", "comprehensive")
            
            if not symbols:
                self.send_error(400, "股票代码不能为空")
                return
            
            # 调用ADK分析工具
            result = adk_portfolio_analysis_tool(symbols, analysis_type)
            
            response = {
                "success": True,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
            
            self.send_json_response(response)
            
        except Exception as e:
            error_response = {
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
            self.send_json_response(error_response, status=500)
    
    def handle_portfolio_report(self):
        """处理投资组合报告请求"""
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            portfolio_data = data.get("portfolioData", "")
            
            if not portfolio_data:
                self.send_error(400, "投资组合数据不能为空")
                return
            
            # 生成投资组合报告
            report = generate_portfolio_report(portfolio_data)
            
            response = {
                "success": True,
                "report": report,
                "timestamp": datetime.now().isoformat()
            }
            
            self.send_json_response(response)
            
        except Exception as e:
            error_response = {
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
            self.send_json_response(error_response, status=500)
    
    def send_json_response(self, data, status=200):
        """发送JSON响应"""
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        json_data = json.dumps(data, ensure_ascii=False, indent=2)
        self.wfile.write(json_data.encode('utf-8'))
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {format % args}")


def run_server(port=8080):
    """运行Web服务器"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, InvestmentAnalysisHandler)
    
    print(f"🚀 投资分析智能体系统Web服务器启动")
    print(f"📊 访问地址: http://localhost:{port}")
    print(f"💡 健康检查: http://localhost:{port}/api/health")
    print(f"🔧 示例数据: http://localhost:{port}/api/examples")
    print("")
    print("按 Ctrl+C 停止服务器")
    print("")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        httpd.shutdown()


if __name__ == "__main__":
    run_server()
