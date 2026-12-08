
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Netflix Clone</title>
        <style>
            body {
                background: #141414;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 80px;
            }
            h1 { color: #e50914; }
            .movie {
                display: inline-block;
                background: #333;
                padding: 25px;
                margin: 10px;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <h1>NETFLIX CLONE</h1>
        <h2>Welcome to Movie Streaming</h2>
        <div class="movie">Action Movies</div>
        <div class="movie">Comedy Movies</div>
        <div class="movie">Drama Movies</div>
        <h3>Deployed using AWS EKS and Kubernetes</h3>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(status="healthy"), 200

@app.route("/api")
def api():
    return jsonify(
        application="Netflix Clone",
        status="running",
        version="1.0"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)