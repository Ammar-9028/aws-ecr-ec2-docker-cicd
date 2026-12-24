from flask import Flask, jsonify
import os
from datetime import datetime, timezone

app = Flask(__name__)

@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>DevOps Deployment Demo</title>
        <style>
          body { font-family: Arial, sans-serif; background: #f3f6fb; margin: 0; }
          main { max-width: 760px; margin: 8vh auto; padding: 32px; background: white;
                 border-radius: 16px; box-shadow: 0 8px 30px #17255418; }
          h1 { color: #173b70; } .tag { display: inline-block; padding: 7px 12px;
                 background: #e7f8ed; color: #176b35; border-radius: 20px; }
          code { background: #f1f5f9; padding: 3px 6px; border-radius: 5px; }
        </style>
      </head>
      <body><main>
        <span class="tag">Application is running</span>
        <h1>Docker CI/CD Deployment Demo</h1>
        <p>This Flask application was containerized with Docker and deployed to AWS EC2.</p>
        <p><b>Pipeline:</b> GitHub Actions → Amazon ECR → AWS Systems Manager → EC2</p>
        <p><b>Container port:</b> <code>5000</code></p>
        <p>Check <code>/health</code> for the application health status.</p>
      </main></body>
    </html>
    """

@app.get("/health")
def health():
    return jsonify(
        status="healthy",
        app="aws-ecr-ec2-docker-cicd",
        timestamp=datetime.now(timezone.utc).isoformat()
    ), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
