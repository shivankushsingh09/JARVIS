import os

# Kill all current python processes running app.py (except maybe this one, but it's a script)
print("Closing all JARVIS instances...")
os.system('taskkill /F /IM python.exe /T')
print("Note: This terminal might close if it's running python. Please restart only one instance of app.py.")
