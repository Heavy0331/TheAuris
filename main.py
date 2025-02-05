import tkinter as tk
from hidpi_tk import DPIAwareTk
from ui import App

"""
secret_key = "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"
client = OpenAI(api_key=secret_key)
"""

# the main entrypoint of the application

# debug switch -- set to True to enable debug logging
debug_switch = True

root = DPIAwareTk()
root.geometry("640x480")
entry = App(root, debug_switch=debug_switch)
entry.mainloop()
