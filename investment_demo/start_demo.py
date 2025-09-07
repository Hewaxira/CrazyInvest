#!/usr/bin/env python3
"""
Investment Demo Startup Script
"""
import uvicorn
import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

if __name__ == "__main__":
    print("🚀 Starting Investment Demo API...")
    print("=" * 50)
    print("📊 Investment Analysis Platform")
    print("🤖 AI-Powered Portfolio Management")
    print("=" * 50)
    print()
    print("🌐 API Documentation: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/health")
    print("📈 Demo Portfolio: http://localhost:8000/demo/portfolio")
    print()
    print("📝 Available Endpoints:")
    print("  • POST /portfolio - Create portfolio")
    print("  • GET /portfolio/{user_id} - Get portfolio")
    print("  • PUT /portfolio/{user_id} - Update portfolio")
    print("  • GET /analysis/{symbol} - Technical analysis")
    print("  • POST /sentiment-analysis - Sentiment analysis")
    print("  • GET /comprehensive-analysis/{symbol} - Full analysis")
    print()
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)
