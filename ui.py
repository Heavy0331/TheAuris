# This is where the frontend of the app lives

import tkinter as tk
import data


class App(tk.Frame):
    def __init__(self, master, debug_switch=False):
        super().__init__(master)
        self.grid()

        # Set window title
        self.master.title("The Observer v0.0.4-alpha")

        ############################ FUNCTIONS ###############################
        def character_perk_info():
            name = character_input.get()
            # enable the widget, clear its contents, set its contents, and then disable it again
            try:
                result = data.get_character_perks(name, debug_switch)
                character_infobox.config(state='normal')
                character_infobox.delete(1.0, tk.END)
                character_infobox.insert(tk.END,
                         f"{name} is a {result['alignment']} with the perks: "
                               f"{result[name][0]}, {result[name][1]}, and {result[name][2]}.")
                character_infobox.config(state='disabled')
            except IndexError:
                character_infobox.config(state='normal')
                character_infobox.delete(1.0, tk.END)
                character_infobox.insert(tk.END, f'Unknown character: {name}')
                character_infobox.config(state='disabled')

        def perk_description_info():
            perk_name = perk_name_entry.get()
            try:
                result = data.get_perk_description(perk_name, debug_switch)
                if result['Context'] is None:
                    perk_description_infobox_var.set(
                        f"{perk_name} is a {result['Uniqueness']} "
                        f"perk that has the following effects: {result['Description']}"
                    )
                else:
                    perk_description_infobox_var.set(
                        f"{perk_name} is a {result['Uniqueness']} "
                        f"perk that has the following effects: {result['Description']}."
                        f"Additional Context: {result['Context']}"
                    )
            except Exception as e:
                perk_description_infobox_var.set(f"Error: {str(e)}")
        ########################################################################

        ######################### HEADER ###############################
        header_label = tk.Label(
            master,
            text="The Observer",
            font=("Helvetica", 16, "bold"),
            pady=10
        )
        header_label.grid(row=0, column=0, columnspan=2, pady=(10, 20))
        ####

        ################## CHARACTER INFO SECTION ####################
        character_frame = tk.Frame(master)
        character_frame.grid(row=1, column=0, padx=10, pady=10, sticky="n")

        # Character Info Widgets
        output_title_label = tk.Label(character_frame, text="Enter a character name:")
        output_title_label.grid(row=0, column=0, columnspan=2, pady=5)

        character_input = tk.Entry(character_frame)
        character_input.grid(row=1, column=0, columnspan=2, pady=5)

        character_infobox_scrollbar = tk.Scrollbar(character_frame)
        character_infobox = tk.Text(
            character_frame,
            height=5,
            width=50,
            yscrollcommand=character_infobox_scrollbar.set,
            wrap="word"
        )
        character_infobox_scrollbar.config(command=character_infobox.yview)
        character_infobox.config(state='disabled')
        character_infobox.grid(row=2, column=0, columnspan=2, pady=10)
        ##############################################################

        info_lookup_button = tk.Button(
            character_frame,
            text="Get Character Perks",
            command=character_perk_info
        )
        info_lookup_button.grid(row=3, column=0, columnspan=2, pady=10)

        # Perk Info Frame
        perk_frame = tk.Frame(master)
        perk_frame.grid(row=1, column=1, padx=10, pady=10, sticky="n")

        # Perk Info Widgets

        perk_name_label = tk.Label(perk_frame, text="Enter a perk name:")
        perk_name_label.grid(row=0, column=0, pady=5)

        perk_name_entry = tk.Entry(perk_frame)
        perk_name_entry.grid(row=1, column=0, pady=5)

        perk_description_infobox_var = tk.StringVar()
        perk_description_infobox = tk.Label(
            perk_frame,
            text="",
            wraplength=400,
            justify="left",
            textvariable=perk_description_infobox_var
        )
        perk_description_infobox.grid(row=2, column=0, pady=10)

        perk_description_button = tk.Button(
            perk_frame,
            text="Get Perk Description",
            command=perk_description_info
        )
        perk_description_button.grid(row=3, column=0, pady=10)

        # AI Test Widgets
        ai_response_textvar = tk.StringVar()
        ai_test_button = tk.Button(
            master,
            text='Test AI functionality',
            command=lambda: ai_response_textvar.set(
                data.send_ai_request(
                    "Explain this perk" + perk_description_infobox_var.get()
                )
            )
        )
        ai_test_button.grid(row=2, column=0, pady=10, sticky="w")

        ai_response_box = tk.Label(
            master,
            textvariable=ai_response_textvar,
            wraplength=400,
            justify='left'
        )
        ai_response_box.grid(row=2, column=1, pady=10, sticky="w")
