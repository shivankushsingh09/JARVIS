from flask import Flask, render_template, jsonify, request
import datetime
try:
    import google.generativeai as genai
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("WARNING: google-generativeai not found. Advanced AI features will be disabled.")
    print("To fix this, run: pip install google-generativeai")


import os
import subprocess

app = Flask(__name__)

# Configure Gemini AI
# [IMPORTANT] REPLACE 'YOUR_API_KEY_HERE' WITH YOUR ACTUAL GOOGLE GEMINI API KEY
GEMINI_API_KEY = "AIzaSyAeA7h5L0ujPxcQ-LWDX754OzNfJesBPFE"

if AI_AVAILABLE:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-pro')
    except Exception as e:
        AI_AVAILABLE = False
        print(f"AI Configuration Error: {e}")


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/command', methods=['POST'])
def handle_command():
    data = request.json
    command = data.get('command', '').lower()
    
    # 1. Shell Command Execution (High Priority)
    # Detects if user wants to "run", "execute", or "write" a command
    exec_keywords = ['run', 'execute', 'write', 'terminal']
    if any(key in command for key in exec_keywords) or ('cmd' in command and ' ' in command):
        # Extract the actual command
        target_cmd = command
        # Remove common intro phrases
        for phrase in ['write command in my cmd', 'write command in cmd', 'run command', 'execute command', 'run', 'execute', 'write']:
            if target_cmd.startswith(phrase):
                target_cmd = target_cmd.replace(phrase, '', 1)
        
        target_cmd = target_cmd.replace('in my cmd', '').replace('in cmd', '').strip()
        
        if target_cmd:
            try:
                # 'start cmd /k' opens a NEW visible window and runs the command
                subprocess.Popen(f'start cmd /k "{target_cmd}"', shell=True)
                return jsonify({"response": f"Executing '{target_cmd}' in a new terminal, sir.", "url": None})
            except Exception as e:
                return jsonify({"response": f"System execution failure: {e}", "url": None})

    # 2. System Commands & Robust Web Opening
    if 'open' in command:
        site_query = command.replace('open', '').replace('my', '').replace('account', '').strip()
        
        # Web Shortcuts
        if 'google' in site_query:
            return jsonify({"response": "Opening Google, sir.", "url": "https://www.google.com"})
        elif 'youtube' in site_query:
            return jsonify({"response": "Opening YouTube, sir.", "url": "https://www.youtube.com"})
        elif 'facebook' in site_query:
            return jsonify({"response": "Opening Facebook, sir.", "url": "https://www.facebook.com"})
        elif 'instagram' in site_query:
            return jsonify({"response": "Opening Instagram, sir.", "url": "https://www.instagram.com"})
        elif 'twitter' in site_query or ' x ' in command or command.endswith(' x'):
            return jsonify({"response": "Opening Twitter, sir.", "url": "https://www.twitter.com"})
        elif 'github' in site_query:
            return jsonify({"response": "Opening GitHub, sir.", "url": "https://www.github.com"})
        elif 'yahoo' in site_query:
            return jsonify({"response": "Opening Yahoo, sir.", "url": "https://www.yahoo.com"})
        
        # Local Application Handling (Windows)
        elif 'edge' in site_query or 'browser' in site_query:
            os.system("start msedge")
            return jsonify({"response": "Launching Microsoft Edge, sir.", "url": None})
        elif 'notepad' in site_query:
            os.system("start notepad")
            return jsonify({"response": "Opening Notepad, sir.", "url": None})
        elif 'calculator' in site_query or 'calc' in site_query:
            os.system("start calc")
            return jsonify({"response": "Opening Calculator, sir.", "url": None})
        elif 'cmd' in site_query or 'command prompt' in site_query:
            os.system("start cmd")
            return jsonify({"response": "Launching Command Prompt, sir.", "url": None})
        elif 'powershell' in site_query:
            os.system("start powershell")
            return jsonify({"response": "Opening Windows PowerShell, sir.", "url": None})
        elif 'vs code' in site_query or 'code' in site_query:
            os.system("start code")
            return jsonify({"response": "Launching Visual Studio Code, sir.", "url": None})
        elif 'paint' in site_query or 'mspaint' in site_query:
            os.system("start mspaint")
            return jsonify({"response": "Opening MS Paint, sir.", "url": None})



            
        # Generic .com fallback
        elif site_query:
            clean_site = site_query.replace(' ', '')
            return jsonify({"response": f"Accessing {site_query}, sir.", "url": f"https://www.{clean_site}.com"})

    # 3. General System Queries
    if 'time' in command:
        return jsonify({"response": f"The current time is {datetime.datetime.now().strftime('%H:%M')}.", "url": None})
    elif 'who are you' in command or 'your name' in command:
        return jsonify({"response": "I am JARVIS, your personal artificial intelligence assistant.", "url": None})
    elif 'iron man' in command or 'tony stark' in command:
        return jsonify({"response": "Mr. Stark is currently focusing on the Mark 85 armor, sir.", "url": None})

    # 4. Advanced AI Fallback
    if AI_AVAILABLE:
        try:
            prompt = f"You are JARVIS, the AI assistant from Iron Man. Keep your response brief, professional, and address the user as 'sir'. Command: {command}"
            ai_response = model.generate_content(prompt)
            return jsonify({"response": ai_response.text, "url": None})
        except Exception as e:
            import traceback
            print("-" * 30)
            print(f"AI ERROR LOG:")
            traceback.print_exc()
            print("-" * 30)
            return jsonify({"response": "I'm having trouble connecting to my cognitive cores, sir. It might be a network issue or an API limit.", "url": None})
    
    return jsonify({"response": "Advanced cognitive systems are currently offline, sir. I am operating on basic protocols.", "url": None})




if __name__ == '__main__':
    app.run(debug=True)
