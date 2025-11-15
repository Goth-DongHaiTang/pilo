# pilo - B 站视频搜索下载工具

一个基于 Python 的 B 站视频搜索和音频下载工具，提供现代化的 Web 界面。

## 功能特性

- 🔍 **智能搜索**: 支持关键词搜索 B 站视频
- 🎵 **音频下载**: 一键下载视频音频并转换为 MP3 格式
- 🌐 **Web 界面**: 现代化响应式前端界面
- ⚡ **快速响应**: 基于 FastAPI 的高性能后端
- 📱 **移动友好**: 支持移动设备访问
- 🔄 **实时状态**: 搜索和下载进度实时显示

## 技术栈

- **后端**: FastAPI + bilibili-api-python + Pydantic
- **前端**: HTML5 + CSS3 + JavaScript (ES6+)
- **音视频处理**: FFmpeg
- **异步框架**: asyncio

## 安装和运行

### 前置要求

- Python 3.13+
- FFmpeg
- B 站账号认证信息

### 1. 克隆项目

```bash
git clone https://github.com/your-username/pilo.git
cd pilo
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或者使用 uv（推荐）：

```bash
uv sync
```

### 3. 配置认证信息

在 `api.py` 中配置你的 B 站认证信息：

```python
SESSDATA = "你的SESSDATA"
BILI_JCT = "你的BILI_JCT"
BUVID3 = "你的BUVID3"
```

### 4. 配置 FFmpeg 路径

确保 FFmpeg 可执行文件路径正确：

```python
FFMPEG_PATH = r"ffmpeg.exe"  # 或你的FFmpeg路径
```

### 5. 启动服务器

```bash
python run_server.py
```

或者直接运行：

```bash
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

### 6. 访问应用

打开浏览器访问：http://localhost:8000

## API 接口

### 搜索视频

- **端点**: `POST /search_videos/`
- **参数**: `{"keyword": "搜索关键词"}`
- **返回**: 视频列表信息

### 下载音频

- **端点**: `POST /download_video/`
- **参数**: `{"cleaned_url": "视频URL"}`
- **返回**: 下载状态和文件链接

### 文件下载

- **端点**: `GET /download/{filename}`
- **返回**: 音频文件下载

## 项目结构

```
pilo/
├── main.py                 # 原始命令行下载工具
├── api.py                  # FastAPI后端API服务
├── index.html              # 现代化前端界面
├── run_server.py           # 服务器启动脚本
├── pyproject.toml          # 项目依赖配置
├── uv.lock                 # 依赖锁定文件
├── ffmpeg.exe              # FFmpeg音视频处理工具
└── app/                    # 应用模块目录
    ├── AV2BV.py            # AV/BV号转换工具
    └── search.py           # 搜索功能模块
```

## 使用说明

1. 在搜索框中输入关键词（如"last kiss"）
2. 点击"搜索视频"按钮
3. 浏览搜索结果，点击视频卡片上的"下载音频"按钮
4. 等待下载完成，音频文件将自动下载

## 注意事项

- 请遵守 B 站的使用条款和版权规定
- 仅限个人学习和研究使用
- 下载的内容请勿用于商业用途

## 许可证

本项目采用 GNU General Public License v3.0 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目。

## 免责声明

本项目仅用于学习和研究目的，开发者不对使用本项目产生的任何后果负责。请遵守相关法律法规和平台规定。
