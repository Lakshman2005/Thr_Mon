import socketio
import socketio.exceptions

sio = socketio.Client()

@sio.event
def connect():
    print("Test Client Connected!")

@sio.event
def new_threat(data):
    print("Received threat:", data.get('category'))

@sio.event
def disconnect():
    print("Test Client Disconnected!")

try:
    sio.connect('http://localhost:5000')
    sio.wait()
except Exception as e:
    print(f"Connection failed: {e}")
