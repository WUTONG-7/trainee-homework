import json

# 读取 json 文件
with open("contacts.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 统计各部门人数
count = {}
for item in data:
    dep = item["department"]
    count[dep] = count.get(dep, 0) + 1

# 打印结果
print("各部门人数统计：")
for k, v in count.items():
    print(f"{k}：{v} 人")
