# another_module.py
from .search import filename  # 导入 main.py 中的 filename 变量
import json
import re

from abv_py import av2bv


def read_json_data(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)  # 读取并返回 JSON 数据


# 调用读取函数
data = read_json_data(filename)

# 输出读取的数据
print("读取的 JSON 数据：")

print(data[0]["arcurl"])

url = data[0]["arcurl"]

# 使用正则表达式去掉前缀
cleaned_url = re.sub(r"http://www\.bilibili\.com/video/av", "", url)

print(f"去掉前缀后的 URL: {cleaned_url}")


cleaned_url = av2bv(int(cleaned_url))
print(f"去掉前缀后的 URL: {cleaned_url}")
