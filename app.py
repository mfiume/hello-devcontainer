"""
Hello World Flask Application
A simple web application demonstrating dev containers.
"""

from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

# HTML template for the hello page
HELLO_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello DevContainer</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            text-align: center;
            padding: 40px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        }
        h1 {
            font-size: 3em;
            margin: 0 0 20px 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        .emoji {
            font-size: 4em;
            margin: 20px 0;
            animation: wave 1s ease-in-out infinite;
            display: inline-block;
        }
        @keyframes wave {
            0%, 100% { transform: rotate(0deg); }
            25% { transform: rotate(20deg); }
            75% { transform: rotate(-20deg); }
        }
        .info {
            margin: 20px 0;
            font-size: 1.2em;
        }
        .timestamp {
            margin-top: 30px;
            font-size: 0.9em;
            opacity: 0.8;
        }
        .badge {
            display: inline-block;
            padding: 5px 15px;
            margin: 5px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 20px;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">👋</div>
        <h1>{{ message }}</h1>
        <div class="info">
            <p>Running in a <strong>Dev Container</strong></p>
            <div>
                <span class="badge">🐳 Docker</span>
                <span class="badge">🐍 Python {{ python_version }}</span>
                <span class="badge">🌶️ Flask</span>
            </div>
        </div>
        <div class="timestamp">
            <p>Server time: {{ timestamp }}</p>
        </div>
    </div>
</body>
</html>
"""


@app.route('/')
def hello():
    """Render the hello world page"""
    import sys

    return render_template_string(
        HELLO_TEMPLATE,
        message="Hello, DevContainer World! 🎉",
        python_version=f"{sys.version_info.major}.{sys.version_info.minor}",
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )


@app.route('/api/health')
def health():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'message': 'Dev container is running!'
    }


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Starting Hello DevContainer Flask App")
    print("=" * 60)
    print("📍 Local URL: http://localhost:5000")
    print("🏥 Health check: http://localhost:5000/api/health")
    print("=" * 60)
    print()

    # Run the Flask app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
