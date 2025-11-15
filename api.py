from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio
import os
import json
import re
from bilibili_api import video, Credential, HEADERS, get_client, search
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源，或者根据需要指定来源
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有 HTTP 方法（如 GET, POST, OPTIONS 等）
    allow_headers=["*"],  # 允许所有请求头
)

# 在这里设置 SESSDATA、BILI_JCT 和 BUVID3
SESSDATA = ""
BILI_JCT = ""
BUVID3 = ""
FFMPEG_PATH = r"ffmpeg.exe"  # 修改为实际的 ffmpeg 路径


class VideoSearchRequest(BaseModel):
    keyword: str  # 搜索关键词


class VideoSearchResponse(BaseModel):
    status: str
    message: str
    videos: list = []  # 视频列表


class VideoDownloadRequest(BaseModel):
    cleaned_url: str  # 请求体中的字段


class VideoDownloadResponse(BaseModel):
    status: str
    message: str
    download_url: str = ""  # 下载链接（如果有的话）


@app.post("/search_videos/")
async def search_videos(request: VideoSearchRequest):
    """搜索B站视频"""
    try:
        result = await search.search_by_type(
            request.keyword,
            search_type=search.SearchObjectType.VIDEO,
        )

        # 处理搜索结果
        videos = []
        for video_info in result["result"]:
            # 提取视频信息
            video_data = {
                "author": video_info["author"],
                "arcurl": video_info["arcurl"],
                "title": video_info["title"],
                "image_url": video_info["pic"],
            }
            videos.append(video_data)

        return VideoSearchResponse(
            status="success", message=f"找到 {len(videos)} 个视频", videos=videos
        )

    except Exception as e:
        return VideoSearchResponse(
            status="error", message=f"搜索失败: {str(e)}", videos=[]
        )


@app.post("/download_video/")
async def download_video(
    request: VideoDownloadRequest,
):  # 修改为接受 VideoDownloadRequest 类型的请求
    result = await download_video_logic(
        request.cleaned_url
    )  # 使用 request.cleaned_url 获取数据
    return VideoDownloadResponse(
        status=result["status"],
        message=result["message"],
        download_url=result.get("download_url", ""),
    )


async def download_video_logic(video_url: str):
    """下载视频逻辑"""
    try:
        # 从URL中提取BV号
        bvid = extract_bvid_from_url(video_url)
        if not bvid:
            return {"status": "error", "message": "无法从URL中提取视频ID"}

        credential = Credential(sessdata=SESSDATA, bili_jct=BILI_JCT, buvid3=BUVID3)
        v = video.Video(bvid=bvid, credential=credential)
        download_url_data = await v.get_download_url(0)
        detecter = video.VideoDownloadURLDataDetecter(data=download_url_data)
        streams = detecter.detect_best_streams()

        # 确保static目录存在
        os.makedirs("static", exist_ok=True)

        if detecter.check_flv_mp4_stream():
            # FLV流下载
            await download(streams[0].url, "static/flv_temp.flv", "下载 FLV 音视频流")
            os.system(f"{FFMPEG_PATH} -i static/flv_temp.flv static/video.mp4")
            os.remove("static/flv_temp.flv")
            return {
                "status": "success",
                "message": "视频下载成功",
                "download_url": "/download/video.mp4",
            }
        else:
            # MP4流下载
            await download(streams[1].url, "static/audio_temp.m4s", "下载音频流")
            os.system(
                f"{FFMPEG_PATH} -i static/audio_temp.m4s -vn -acodec libmp3lame -ab 192k static/audio.mp3"
            )
            os.remove("static/audio_temp.m4s")
            return {
                "status": "success",
                "message": "音频下载成功",
                "download_url": "/download/audio.mp3",
            }
    except Exception as e:
        return {"status": "error", "message": f"下载出错: {str(e)}"}


def extract_bvid_from_url(url: str) -> str:
    """从B站URL中提取BV号"""
    # 处理BV号格式
    bv_match = re.search(r"BV[0-9A-Za-z]{10}", url)
    if bv_match:
        return bv_match.group(0)

    # 处理AV号格式
    av_match = re.search(r"av(\d+)", url, re.IGNORECASE)
    if av_match:
        av_number = av_match.group(1)
        # 这里需要将AV号转换为BV号
        # 由于abv-py库需要安装，我们暂时直接返回AV号
        # 在实际使用中应该安装abv-py库进行转换
        return f"av{av_number}"

    return None


async def download(url: str, out: str, intro: str):
    dwn_id = await get_client().download_create(url, HEADERS)
    bts = 0
    tot = get_client().download_content_length(dwn_id)
    with open(out, "wb") as file:
        while True:
            bts += file.write(await get_client().download_chunk(dwn_id))
            print(f"{intro} - {out} [{bts} / {tot}]", end="\r")
            if bts == tot:
                break
    print()


# 提供文件下载的路由
@app.get("/download/{filename}")
async def download_file(filename: str):
    # 假设你将视频文件保存在 "static" 目录下
    file_path = os.path.join("static", filename)
    if os.path.exists(file_path):
        return FileResponse(file_path, media_type="application/octet-stream")
    else:
        raise HTTPException(status_code=404, detail="文件未找到")
