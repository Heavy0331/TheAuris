# This is where the frontend of the app lives (the controller)
debug_switch = True

from flask import Flask, render_template, request
import backend

app = Flask(__name__)

@app.route('/', methods=['GET'])
def entry():
    return render_template('index.html', perks=None, character_name=None)
    
@app.route('/character', methods=['POST'],)
def retrieve_character_info():
    print('Content-Type:' + request.content_type)
    user_input = request.form.get('character_name')
    print(user_input)
    result = backend.get_character_info(user_input)
    return render_template('index.html', perks=result.perks, character_name=result.name)



if __name__ == '__main__':
    print("Running app in headless mode...")
    app.run(debug=True, port=8888)