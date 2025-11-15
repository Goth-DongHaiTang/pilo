from bilibili_api import search, sync
import json
import re

Video_DATA: dict = []
Search_INPUT: str = "last kiss"
filename = re.sub(r'[\/:*?"<>| ]', "_", Search_INPUT) + ".json"
a: json = sync(
    search.search_by_type(
        Search_INPUT,
        search_type=search.SearchObjectType.VIDEO,
    )
)
data = json.dumps(a, ensure_ascii=False, indent=4)
data = json.loads(data)
with open(filename, "w", encoding="utf-8") as f:
    # 遍历 'result' 列表中的每个视频信息
    for video_info in data["result"]:
        # 提取视频信息
        video_info_dict = {
            "author": video_info["author"],
            "arcurl": video_info["arcurl"],
            "title": video_info["title"],
            "image_url": video_info["pic"],
        }
        Video_DATA.append(video_info_dict)
    json.dump(Video_DATA, f, ensure_ascii=False, indent=4)
