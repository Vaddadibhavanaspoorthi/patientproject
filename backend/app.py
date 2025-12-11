import os
import sqlite3
from datetime import datetime
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def db():
    return sqlite3.connect("database.db")


@app.route("/documents/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if not file:
        return jsonify({"error": "No file"}), 400

    if not file.filename.endswith(".pdf"):
        return jsonify({"error": "Only PDF allowed"}), 400

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    conn = db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO documents (filename, filepath, filesize, created_at) VALUES (?, ?, ?, ?)",
        (file.filename, path, os.path.getsize(path), datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Uploaded"}), 201


@app.route("/documents", methods=["GET"])
def list_docs():
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM documents")
    rows = cur.fetchall()
    conn.close()

    docs = []
    for r in rows:
        docs.append({
            "id": r[0],
            "filename": r[1],
            "filepath": r[2],
            "filesize": r[3],
            "created_at": r[4]
        })

    return jsonify(docs)


@app.route("/documents/<int:id>", methods=["GET"])
def download(id):
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT filepath, filename FROM documents WHERE id=?", (id,))
    row = cur.fetchone()
    conn.close()

    if not row:
        return jsonify({"error": "Not found"}), 404

    return send_file(row[0], as_attachment=True, download_name=row[1])


@app.route("/documents/<int:id>", methods=["DELETE"])
def delete(id):
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT filepath FROM documents WHERE id=?", (id,))
    row = cur.fetchone()

    if not row:
        conn.close()
        return jsonify({"error": "Not found"}), 404

    # Check if file exists before deleting
    if os.path.exists(row[0]):
        os.remove(row[0])

    cur.execute("DELETE FROM documents WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})



if __name__ == "__main__":
    app.run(debug=True)
