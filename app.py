from flask import Flask, render_template, request, redirect, url_for
import webview
import backend
import sys

app = Flask(__name__)

@app.route('/', methods=['GET'])
def entry():
    return render_template('index.html', perks=None, character_name=None)
    
@app.route('/character', methods=['POST'],)
def retrieve_character_info():
    # read the form contents and return a new template with the info filled in
    if request.method == 'POST':
        user_input = request.form.get('input_character_name')
        result = backend.get_character_info(user_input)
        return render_template('index.html', perks=result.perks, character_name=result.name)

@app.route('/perk', methods=['GET', 'POST'])
def perk():
    if request.method == 'POST':
        user_input = request.form.get('input_perk_name')
        result = backend.get_perk_info(user_input)
    # renders a page where the user can enter the perk, which then submits to /perk_info
    return render_template('perk.html', perk_name=result.name, perk_description=result.description)

@app.route('/perk_info', methods=['POST'])
def retrieve_perk_info():
    try:
        user_input = request.form.get('input_perk_name')
        result = backend.get_perk_info(user_input)
        return render_template('perk.html', perk_description=result.description)
    except Exception as e:
        return render_template('error.html', error_message=str(e))


@app.route('/favicon.ico')
def favicon():
    return redirect(url_for('static', filename='icon/favicon.ico'))

@app.route('/apple-touch-icon.png')
def apple_touch_icon():
    return redirect(url_for('static', filename='icon/apple-touch-icon.png'))

@app.route('/favicon-16x16.png')
def favicon_16x16():
    return redirect(url_for('static', filename='icon/favicon-16x16.png'))

@app.route('/favicon-32x32.png')
def favicon_32x32():
    return redirect(url_for('static', filename='icon/favicon-32x32.png'))

def gui_entrypoint():
    webview.create_window('The Auris v0.0.9', app)
    webview.start(debug=True)


if __name__ == '__main__':
    if sys.argv[1] == '--headless':
        app.run(debug=True, port=8888)
    elif sys.argv[1] == '--gui':
        gui_entrypoint()
    elif sys.argv[1] == '--help':
        print('Usage: app.py [OPTIONS]\n\n Options:\n\n'
              '--headless\t Run the app in \'headless\' mode.\n'
              '--gui\t\t Run the app in a webview.\n'
              '--help\t\t Display this help message ')
    else:
        print(f'Unknown option: {sys.argv[1]}')
        raise ValueError