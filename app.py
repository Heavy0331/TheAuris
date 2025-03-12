# This is where the frontend of the app lives (the controller)
debug_switch = True

from flask import Flask, render_template, request, redirect, url_for, jsonify
import backend

app = Flask(__name__)

@app.route('/', methods=['GET'])
def entry():
    return render_template('index.html')
    
@app.route('/character', methods=['POST'],)
def retrieve_character_info():
    data = request.get_json(force=True)
    print('Content-Type:' + request.content_type)
    print('Raw Data:' + str(request.data))

    result = backend.get_character_info(data['name'])
    return jsonify({'character_info': result})



if __name__ == '__main__':
    headless_mode_confirm = input("Are you sure you want to start this app in headless mode? (Y/N): ").upper()
    if headless_mode_confirm != 'Y' and headless_mode_confirm != 'N':
        print("Huh?")
    elif headless_mode_confirm == 'Y':
        print("Running app in headless mode...")
        app.run(debug=True, port=8888)
    elif headless_mode_confirm == 'N':
        print("Exiting...")
        exit(0)