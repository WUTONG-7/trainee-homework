第 4 周 · 阶段一结业项目：待办清单服务

用 Python + Flask 写的待办清单小服务，数据存在 SQLite 里。支持三个接口：查看全部待办、新增一条待办、按关键词模糊查询。


做了什么：

- app.py ：全部服务代码，基于 Flask，数据库用 Python 自带的 sqlite3
- 数据表 todos：id（自增主键）、content（待办内容，不允许为空）
- 三个接口：GET /todos、POST /todos、GET /todos?q=关键词
- 数据文件 todo.db 放在运行目录，服务重启后数据还在
- 请求格式不对返回 400，按关键词查不到返回 404


从零开始怎么跑起来：

1. 准备环境
本地已经安装：
• Python3（包含 pip3）
• Git
• WSL Ubuntu

2. 进入项目目录

cd /mnt/d/Chrome\ files/Homework-Zstack/trainee-homework/week04

3. 安装依赖

pip3 install flask

4. 准备文件代码

nano app.py


5. 启动服务

python3 app.py

看到类似下面的输出就说明启动成功了：

 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.28.84.33:5000
Press CTRL+C to quit

第一次启动会自动在 week04 文件夹下创建 todo.db 并建好 todos 表。


6. 另开一个终端

curl http://127.0.0.1:5000/todos

返回 `[ ]` 就是通的（说明库是空的，服务正常）。


接口说明：

| 方法  | 路径                   | 说明                                 |
| ---     | ---                      | ---                                   |
| GET   | /todos                | 返回全部待办，JSON 数组 |
| POST | /todos                | 新增一条待办                    |                         
| GET   | /todos?q=关键词 | 按关键词模糊搜索待办       |

状态码约定：

- 200：查询成功
- 201：新增成功
- 400：请求格式不对（不是 JSON、缺 content 字段、content 不是字符串或为空）
- 404：带 q 查询但没有匹配的待办


curl 调用示例

1. 新增待办

curl -X POST -H "Content-Type: application/json" -d '{"content": "买牛奶"}' http://127.0.0.1:5000/todos


返回示例：

{
  "content": "买牛奶",
  "id": 1
}


2. 查询所有待办

curl http://127.0.0.1:5000/todos


返回：

```json
[
  {
    "content": "买牛奶",
    "id": 1
  }
]


3. 按关键词过滤

curl -G --data-urlencode "q=牛奶" http://127.0.0.1:5000/todos


返回匹配的那条：

[
  {
    "content": "买牛奶",
    "id": 1
  }
]


这里用 -G --data-urlencode 是为了让 curl 自动把中文做 URL 编码。
直接把中文写进 URL（`curl "http://127.0.0.1:5000/todos?q=牛奶"`）也常能工作，但部分终端下中文不会被编码，服务端拿到的会是乱码，结果就是查不到（返回 404）。
写成 `curl "http://127.0.0.1:5000/todos?q=%E7%89%9B%E5%A5%B6"` 也可以。


4. 过滤查不到的情况（返回 404）

curl -i -G --data-urlencode "q=看漫画" http://127.0.0.1:5000/todos

返回 404：

{
  "error": "not found"
}

5. 请求格式不对的情况（返回 400）

缺字段：

curl -i -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "只有 title 没有 content"}'

不是 JSON：

curl -i -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d 'not json'

content 是空字符串：

curl -i -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"content": ""}'


以上三种都返回 400：

{
  "error": "bad request, need non-empty content string"
}


6. 验证数据持久化

新增几条之后，Ctrl+C 停掉服务，再 python app.py重新启动，然后：
curl http://127.0.0.1:5000/todos

之前新增的待办还在，说明数据已经落到 todo.db 里了。



项目结构

week04/
├── app.py       # 服务代码
├── README.md    # 本文件
├── .gitignore   # 忽略 todo.db、__pycache__、venv 等不该入库的文件
└── todo.db      # 启动后自动生成


## 遇到的问题

1. 中文查询参数 404：直接在 URL 里写中文时，有的终端（比如 Windows 下的 curl）不会做 URL 编码，服务端拿到的 q 是乱码，匹配不到就返回 404。改用 curl -G --data-urlencode "q=关键词"，让 curl 先编码再发，就能正常查到。
2. 空内容不该入库：一开始 {"content": ""}和只有空格的 content 都能写入成功。后面加了 data["content"].strip() 的校验，空内容返回 400。


