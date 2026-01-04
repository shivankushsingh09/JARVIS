from flask import Flask, render_template, jsonify, request
import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/command', methods=['POST'])
def handle_command():
    data = request.json
    command = data.get('command', '').lower()
    
    response = "I am at your service, sir."
    
    if 'time' in command:
        response = f"The current time is {datetime.datetime.now().strftime('%H:%M')}."
    elif 'who are you' in command:
        response = "I am JARVIS, your personal artificial intelligence assistant."
    elif 'iron man' in command:
        response = "Mr. Stark is currently unavailable, but I can assist you with your requests."
        
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
