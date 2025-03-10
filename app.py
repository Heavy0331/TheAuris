# This is where the frontend of the app lives
debug_switch = True

from flask import Flask, render_template, request, redirect, url_for
from backend import get_character_info, get_perk_info  # Import functions from backend.py

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def handle_form():
    if request.method == 'POST':
        # Handle form submission and get character info
        character_name = request.form.get('character_name')
        debug = True  # Set to True if you want debug information

        # Call the function from backend.py to get character info
        character_info = get_character_info(character_name, debug)
        
        # Do something with the character info, e.g., pass it to a template
        return render_template('character_info.html', character_info=character_info)

    return render_template('form.html')

@app.route('/perk', methods=['GET', 'POST'])
def handle_perk_form():
    if request.method == 'POST':
        perk_name = request.form.get('perk_name')
        debug = True  # Set to True if you want debug information

        # Call the function from backend.py to get perk info
        perk_info = get_perk_info(perk_name, debug)

        # Do something with the perk info, e.g., pass it to a template
        return render_template('perk_info.html', perk_info=perk_info)

    return render_template('perk_form.html')

if __name__ == '__main__':
    app.run(debug=True)
