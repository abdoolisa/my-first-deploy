from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Abdullahi Abubakar Isa | Developer</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
            body { background: #0f172a; color: white; min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; }
            .card { background: #1e293b; max-width: 520px; width: 100%; padding: 40px 30px; border-radius: 24px; text-align: center; box-shadow: 0 20px 50px rgba(0,0,0,0.5); border: 1px solid #334155; }
            .badge { background: #22c55e; color: #052e16; padding: 6px 14px; border-radius: 100px; font-size: 13px; font-weight: bold; display: inline-block; }
            .avatar { width: 90px; height: 90px; background: #38bdf8; color: #0f172a; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 38px; font-weight: bold; margin: 20px auto 0; }
            h1 { font-size: 32px; margin: 15px 0 5px; line-height: 1.2; }
            h1 span { color: #38bdf8; }
            .location { color: #94a3b8; font-size: 15px; margin-bottom: 12px; }
            p { color: #94a3b8; line-height: 1.6; font-size: 15px; }
            .stats { display: flex; gap: 10px; margin: 25px 0; }
            .stat { background: #0f172a; flex: 1; padding: 15px 5px; border-radius: 14px; }
            .stat b { display: block; font-size: 18px; color: white; }
            .stat small { color: #94a3b8; font-size: 12px; }
            .btn { display: block; background: #38bdf8; color: #0f172a; text-decoration: none; padding: 14px; border-radius: 12px; font-weight: bold; font-size: 16px; margin-top: 10px; }
            .btn2 { background: #25D366; color: white; }
            .btn3 { background: transparent; border: 1px solid #334155; color: white; }
            .footer { margin-top: 20px; font-size: 13px; color: #64748b; }
        </style>
    </head>
    <body>
        <div class="card">
            <span class="badge">LIVE ON THE INTERNET</span>
            <div class="avatar">AA</div>
            <h1>Abdullahi Abubakar <span>Isa</span></h1>
            <div class="location">Kano, Nigeria</div>
            <p>Python Developer. I built this website with Flask, pushed it to GitHub, and deployed it to Render. This is my first live project, and I am just getting started.</p>
            <div class="stats">
                <div class="stat"><b>100%</b><small>Deployed</small></div>
                <div class="stat"><b>Python</b><small>Flask</small></div>
                <div class="stat"><b>Kano</b><small>Nigeria</small></div>
            </div>
            <a class="btn" href="https://github.com/abdoolisa" target="_blank">View My GitHub</a>
            <a class="btn btn2" href="https://wa.me/2348032364280" target="_blank">Chat on WhatsApp</a>
            <a class="btn btn3" href="mailto:abdoolm2@gmail.com">Email Me</a>
            <div class="footer">Built by Abdullahi • 2026</div>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)