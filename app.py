from flask import Flask, render_template, jsonify
import psutil
import platform
import socket
from datetime import datetime

app = Flask(__name__)


def system_stats():
    boot = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot
    return {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "python": platform.python_version(),
        "cpu": psutil.cpu_percent(interval=0.4),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "uptime": str(uptime).split('.')[0],
        "time": datetime.now().strftime('%d %b %Y, %I:%M:%S %p')
    }

@app.route('/')
def index():
    return render_template('index.html', stats=system_stats())


@app.route('/api/stats')
def api_stats():
    return jsonify(system_stats())


@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
