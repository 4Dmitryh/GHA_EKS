from flask import Flask, request
import os

def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        message = os.getenv("MESSAGE", "Hello from Flask on Kubernetes! 🚀")
        return f"""
        <html>
            <head>
                <title>Python Docker App</title>
                <style>
                    body {{
                        font-family: Arial, sans-serif;
                        text-align: center;
                        margin-top: 50px;
                        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
                        color: #fff;
                        min-height: 100vh;
                        display: flex;
                        flex-direction: column;
                        justify-content: center;
                        align-items: center;
                    }}
                    h1 {{
                        font-size: 2.5rem;
                        margin-bottom: 16px;
                        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
                        -webkit-background-clip: text;
                        -webkit-text-fill-color: transparent;
                        background-clip: text;
                    }}
                    .message {{
                        font-size: 1.2rem;
                        color: #b0b0b0;
                        max-width: 600px;
                        line-height: 1.6;
                    }}
                    .badge {{
                        display: inline-block;
                        margin-top: 24px;
                        padding: 8px 20px;
                        background: rgba(58, 123, 213, 0.2);
                        border: 1px solid rgba(58, 123, 213, 0.4);
                        border-radius: 50px;
                        font-size: 0.85rem;
                        color: #7db5f7;
                        letter-spacing: 1px;
                    }}
                </style>
            </head>
            <body>
                <h1>Hello from Flask on Kubernetes! 🚀</h1>
                <p class="message">{message}</p>
                <span class="badge">KUBERNETES • FLASK • PYTHON</span>
            </body>
        </html>
        """

    return app

if __name__ == "__main__":
    app = create_app()
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port, debug=True)