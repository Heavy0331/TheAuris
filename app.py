# This is where the frontend of the app lives (the controller)
debug_switch = True

from flask import Flask, render_template, request, redirect
import backend

app = Flask(__name__)

@app.route('/', methods=['GET'])
def entry():
    return render_template('index.html', perks=None, character_name=None)
    
@app.route('/character', methods=['POST'],)
def retrieve_character_info():
    if request.method == 'POST':
        print('Content-Type:' + request.content_type)
        user_input = request.form.get('input_character_name')
        print(user_input)
        result = backend.get_character_info(user_input)
        return render_template('index.html', perks=result.perks, character_name=result.name)
    

@app.route('/perk', methods=['POST'])
def retrieve_perk_info():
    if request.method == 'POST':
        print('Content-Type' + request.content_type)
        user_input = request.form.get('input_perk_name')
        result = backend.get_perk_info(user_input)
        print(f'returned {result}')
        return render_template('index.html', perk_name=result.name, perk_description=result.description)


if __name__ == '__main__':
    print("Running app in headless mode...")
    app.run(debug=True, port=8888)