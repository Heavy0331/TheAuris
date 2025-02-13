import platform
import tkinter as tk
from ui import App

"""
secret_key = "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"
client = OpenAI(api_key=secret_key)
"""

# the main entrypoint of the application

# debug switch -- set to True to enable debug logging
debug_switch = True

# TODO: find a replacement for DPIAwareTk() that natively supports all platforms
if platform.system() == 'Windows':
    from hidpi_tk import DPIAwareTk
    root = DPIAwareTk()
else:
    root = tk.Tk()
root.geometry("1280x720")
entry = App(root, debug_switch=debug_switch)
entry.mainloop()
