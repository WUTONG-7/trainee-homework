from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
app.json.ensure_ascii = False   # 中文直接输出，不转成 \uXXXX
DB_FILE = "todo.db"

# 初始化数据库、建表
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

# 获取数据库连接
def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# 1. GET /todos: 全部待办；带 ?q=xxx 则过滤
@app.route("/todos", methods=["GET"])
def get_todos():
    q = request.args.get("q")
    db = get_db()
    if q is not None:
        rows = db.execute("SELECT * FROM todos WHERE content LIKE ?", (f"%{q}%",)).fetchall()
        # 有 q 但是没有匹配结果，返回 404
        if len(rows) == 0:
            db.close()
            return jsonify({"error": "not found"}), 404
    else:
        rows = db.execute("SELECT * FROM todos").fetchall()
    db.close()
    res = [dict(row) for row in rows]
    return jsonify(res)


# 2. POST /todos: 新增待办，校验格式
@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()
    # 没有 json、缺少 content 字段 -> 400
    if not data or "content" not in data or not isinstance(data["content"], str):
        return jsonify({"error": "bad request, need content string"}), 400
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO todos (content) VALUES (?)", (data["content"],))
    db.commit()
    new_id = cur.lastrowid
    db.close()
    return jsonify({"id": new_id, "content": data["content"]}), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)

