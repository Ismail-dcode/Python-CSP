
from flask import Flask, render_template_string
import psutil

app = Flask(__name__)

@app.route("/")
def dashboard():

    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>System Monitoring Dashboard</title>
        <style>
            body {
                background: #111827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 50px;
            }

            .container {
                display: flex;
                justify-content: center;
                gap: 25px;
                margin-top: 40px;
            }

            .card {
                background: #1f2937;
                padding: 30px;
                border-radius: 12px;
                width: 250px;
            }

            h1 { color: #38bdf8; }
            h2 { color: #34d399; }
            p { color: #d1d5db; }
        </style>
    </head>

    <body>

        <h1>System Monitoring Dashboard</h1>
        <p>PC Resource Usage</p>

        <div class="container">

            <div class="card">
                <h2>RAM Usage</h2>
                <h1>{{ memory }}%</h1>
                <p>Used: {{ ram_used }} GB</p>
                <p>Total: {{ ram_total }} GB</p>
            </div>

            <div class="card">
                <h2>Disk Usage</h2>
                <h1>{{ disk }}%</h1>
                <p>Used: {{ disk_used }} GB</p>
                <p>Total: {{ disk_total }} GB</p>
            </div>

        </div>

    </body>
    </html>
    """

    return render_template_string(
        html,
        memory=memory.percent,
        ram_used=round(memory.used / 1024**3, 2),
        ram_total=round(memory.total / 1024**3, 2),
        disk=disk.percent,
        disk_used=round(disk.used / 1024**3, 2),
        disk_total=round(disk.total / 1024**3, 2)
    )


if __name__ == "__main__":
    app.run(debug=True)
