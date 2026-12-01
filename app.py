from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Abuja Dev | Live</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
            body { background: #0f172a; color: white; min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; }
            .card { background: #1e293b; max-width: 500px; width: 100%; padding: 40px 30px; border-radius: 24px; text-align: center; box-shadow: 0 20px 50px rgba(0,0,0,0.5); border: 1px solid #334155; }
            .badge { background: #22c55e; color: #052e16; padding: 6px 14px; border-radius: 100px; font-size: 13px; font-weight: bold; display: inline-block; }
            h1 { font-size: 38px; margin: 20px 0 10px; line-height: 1.1; }
            h1 span { color: #38bdf8; }
            p { color: #94a3b8; line-height: 1.6; font-size: 16px; }
            .stats { display: flex; gap: 10px; margin: 25px 0; }
            .stat { background: #0f172a; flex: 1; padding: 15px 5px; border-radius: 14px; }
            .stat b { display: block; font-size: 20px; color: white; }
            .stat small { color: #94a3b8; font-size: 12px; }
            .btn { display: block; background: #38bdf8; color: #0f172a; text-decoration: none; padding: 14px; border-radius: 12px; font-weight: bold; font-size: 16px; margin-top: 10px; }
            .btn2 { background: transparent; border: 1px solid #334155; color: white; }
        </style>
    </head>
    <body>
        <div class="card">
            <span class="badge">● LIVE ON THE INTERNET</span>
            <h1>Hello, I'm a<br><span>Developer from Abuja</span></h1>
            <p>I built this website with Python & Flask, pushed it to GitHub, and deployed it to Render. No localhost. This is real.</p>
            <div class="stats">
                <div class="stat"><b>100%</b><small>Deployed</small></div>
                <div class="stat"><b>Python</b><small>Flask</small></div>
                <div class="stat"><b>Abuja</b><small>Nigeria</small></div>
            </div>
            <a class="btn" href="https://github.com" target="_blank">View My GitHub →</a>
            <a class="btn btn2" href="/">Refresh Page ↻</a>
            <p style="margin-top:20px; font-size:13px;">Built by you • 2026</p>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
    """

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)