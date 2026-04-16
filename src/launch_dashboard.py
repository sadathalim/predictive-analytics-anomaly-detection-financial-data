
import os
import threading
import time
import webbrowser
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from config import DASHBOARD_DIR

def start_dashboard_server(host="127.0.0.1", port=8000):
    os.chdir(DASHBOARD_DIR)
    server = ThreadingHTTPServer((host, port), SimpleHTTPRequestHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    dashboard_url = f"http://{host}:{port}"
    time.sleep(1)
    webbrowser.open(dashboard_url)
    print(f"Dashboard is running at {dashboard_url}")
    print("Press Ctrl + C to stop the dashboard server.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        server.shutdown()
        print("Dashboard server stopped.")
