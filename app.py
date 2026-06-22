from flask import Flask, jsonify, request
from database import init_db, get_all_memos, get_memo, create_memo,update_memo, delete_memo

app = Flask(__name__)

# 表示をJSONから変更する
app.json.ensure_ascii = False

# アプリ起動時にDBを初期化
init_db()

@app.route("/api/memos", methods=["GET"])
def api_get_memos():
    """メモを取得する"""
    memos = get_all_memos()
    return jsonify(memos)

@app.route("/api/memos", methods=["POST"])
def api_create_memo():
    """新しいメモを作成する"""
    data = request.get_json()

    # バリデーション（入力チェック）
    if not data:
        return jsonify({"error": "リクエストボディが空です"}), 400

    title = data.get("title")
    body = data.get("body")

    if not title or not body:
        return jsonify({"error": "title と body は必須です"}), 400

    # メモを作成
    memo_id = create_memo(title, body)

    # 作成したメモを取得して返す
    memo = get_memo(memo_id)
    return jsonify(memo), 201

@app.route("/api/memos/<int:id>", methods=["GET"])
def api_get_memo(id):
    """指定されたIDのメモを取得する"""
    memo = get_memo(id)
    
    if not memo:
        return jsonify({"error": "メモが見つかりません"}), 401
    return jsonify(memo) 
   

if __name__ == "__main__":
    app.run(debug=True)