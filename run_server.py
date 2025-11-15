#!/usr/bin/env python3
"""
B站视频搜索下载工具 - 服务器启动脚本
"""

import uvicorn
import os

if __name__ == "__main__":
    print("启动B站视频搜索下载工具服务器...")
    print("访问地址: http://localhost:8000")
    print("前端页面: http://localhost:8000/index.html")
    print("按 Ctrl+C 停止服务器")

    # 启动FastAPI服务器
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True, log_level="info")
