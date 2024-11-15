import tkinter as tk
from ui import App

"""
secret_key = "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"
client = OpenAI(api_key=secret_key)
"""

# the main entrypoint of the application
root = tk.Tk()
root.geometry("640x480")
entry = App(root)
entry.mainloop()
