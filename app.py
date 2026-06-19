import http.server
import socketserver
import threading
import os
import webbrowser
import rumps

PORT = 6969
HTML_FILE = "/Users/shyamangkukaushikdutta/Documents/app/periodic/main.html"


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


class SingleFileHandler(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        if self.path == '/' or self.path == f'/{HTML_FILE}':

            if not os.path.exists(HTML_FILE):
                self.send_error(404, "File not found")
                return

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Cache-Control", "public, max-age=3600")
            self.end_headers()

            with open(HTML_FILE, "rb") as f:
                self.copyfile(f, self.wfile)

        else:
            self.send_error(404)

    def log_message(self, format, *args):
        pass


class ServerApp(rumps.App):

    def __init__(self):
        super().__init__(
            name="Periodic Table",
            title="☠️",
            quit_button=None
        )

        self.menu = [
            "Status: Running on 6969",
            "Open in Browser",
            "Restart Server",
            None,
            "Quit"
        ]

        self.start_server()

    def start_server(self):
        self.server = ReusableTCPServer(
            ("0.0.0.0", PORT),
            SingleFileHandler
        )

        self.thread = threading.Thread(
            target=self.server.serve_forever,
            daemon=True
        )

        self.thread.start()

    def stop_server(self):
        self.server.shutdown()
        self.server.server_close()

    @rumps.clicked("Open in Browser")
    def open_browser(self, _):
        webbrowser.open(
            f"http://localhost:{PORT}"
        )

    @rumps.clicked("Restart Server")
    def restart_server(self, _):

        try:
            self.stop_server()
        except:
            pass

        self.start_server()

    @rumps.clicked("Quit")
    def quit_app(self, _):

        try:
            self.stop_server()
        except:
            pass

        rumps.quit_application()


if __name__ == "__main__":
    ServerApp().run()