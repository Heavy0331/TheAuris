import tkinter as tk
import data


class App(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()

        master.title = f'The Observer v0.0.1-alpha'

        window_frame = tk.Frame(master)
        window_frame.pack(padx=10)

        output_field = tk.Label(text="")
        output_field.pack(padx=10)

        character_box_input = tk.StringVar()
        character_box = tk.Entry(window_frame, textvariable=character_box_input)
        character_box.pack(padx=20)

        def set_label_text(text: str, label: tk.Label):
            label.config(text=text)

        lookup_button = tk.Button(text='Lookup Survivor Info',
                                  command=lambda: set_label_text(data.get_perks(character_box_input.get()),
                                                                 output_field))
        lookup_button.pack(padx=10)
