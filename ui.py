import app
import webview
from threading import Thread

def start_flask():
    """Runs Flask in a separate thread to avoid blocking the main thread."""
    app.app.run(host="127.0.0.1", port=8888, debug=False, use_reloader=False)

def tkinter_entrypoint():
    """Starts the WebView window after ensuring Flask is running."""
    webview.create_window(title='Webview Test', url='http://127.0.0.1:8888')
    webview.start()

if __name__ == "__main__":
    flask_thread = Thread(target=start_flask, daemon=True)
    flask_thread.start()

    tkinter_entrypoint()
