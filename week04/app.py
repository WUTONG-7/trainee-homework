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

# 1. GET /todos: 返回全部待办
@app.route("/todos", methods=["GET"])
def get_todos():
    db = get_db()
    rows = db.execute("SELECT * FROM todos").fetchall()
    db.close()
    res = [dict(row) for row in rows]
    return jsonify(res)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)

