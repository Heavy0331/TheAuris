import tkinter as tk
import data


class App(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.pack()

        master.title = f'The Observer v0.0.1-alpha'

        window_frame = tk.Frame(master)
        window_frame.pack(padx=10)

        output_field = tk.Label(text="Enter a character name")
        output_field.pack(padx=10)

        character_infobox_var = tk.StringVar()
        character_infobox = tk.Label(self, textvariable=character_infobox_var)
        character_infobox.pack(padx=20)

        character_input = tk.Entry()
        character_input.pack(padx=10)

        def set_text():
            name = character_input.get()
            try:
                result = data.get_unique_perks(name)
                output_field.config(text=f"{name} is a {result['alignment']} with the perks {result[name][0]}, "
                                         f"{result[name][1]}, and {result[name][2]}.")
            except IndexError:
                output_field.config(text=f'Unknown character: {name}')

        lookup_button = tk.Button(text='Lookup Character Info', command=set_text)

        lookup_button.pack(padx=10)
