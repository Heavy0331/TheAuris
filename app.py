from flask import Flask, render_template, request, redirect, url_for, jsonify
import webview
import backend
import sys

app = Flask(__name__)

@app.route('/', methods=['GET'])
def entry():
    return render_template('index.html.jinja')


@app.route('/character', methods=['POST'])
def character():
    data = request.get_json()
    character_info = backend.get_character_info(data['character'])
    return jsonify(character_info)


@app.route('/perk', methods=['GET', 'POST'])
def perk():
    if request.method == 'POST':
        data = request.get_json()
        perk_info = backend.get_perk_info(data['perk'])
        return jsonify(perk_info.to_dict())
    elif request.method == 'GET':
        data = request.form.get('input_perk_name')
        result = backend.get_perk_info(data)
        return render_template('index.html.jinja')
    else:
        return None

@app.route('/addon', methods=['POST'])
def addon():
    if request.method == 'POST':
        data = request.get_json()
        addon_info = backend.get_addon_info(data['addon'])
        
        return jsonify(addon_info.to_dict())
    return None


@app.route('/favicon.ico')
def favicon():
    return redirect(url_for('static', filename='icon/favicon.ico'))

@app.route('/favicon-16x16.png')
def favicon_16x16():
    return redirect(url_for('static', filename='icon/favicon-16x16.png'))


@app.route('/favicon-32x32.png')
def favicon_32x32():
    return redirect(url_for('static', filename='icon/favicon-32x32.png'))

@app.route('/android-chrome-192x192.png')
def android_chrome_192x192_icon():
    return redirect(url_for('static', filename='icon/android-chrome-192x192.png'))

@app.route('/android-chrome-512x512.png')
def android_chrome_512x512_icon():
    return redirect(url_for('static', filename='icon/android-chrome-512x512.png'))
@app.route('/apple-touch-icon.png')
def apple_touch_icon():
    return redirect(url_for('static', filename='icon/apple-touch-icon.png'))

@app.route('/apple-touch-icon-precomposed.png')
def apple_touch_icon_precomposed():
    return redirect(url_for('static', filename='icon/apple-touch-icon.png'))


def gui_entrypoint():
    webview.create_window('The Auris v0.1.0', app)
    webview.start(debug=True)


if __name__ == '__main__':
    try:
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
    except:
        app.run(debug=True, port=8888)