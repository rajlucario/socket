# app.py
from flask import Flask, render_template, request
from flask_socketio import SocketIO, send, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey'
socketio = SocketIO(app)

@app.route('/')
def index():
    """Serve the index page."""
    return render_template('index.html')

# This event is triggered when a new user connects.
@socketio.on('connect')
def handle_connect():
    """Send the client their unique session ID when they connect."""
    # The request.sid is a unique ID for the client's session.
    emit('connected', {'sid': request.sid})
    print(f"Client connected: {request.sid}")

@socketio.on('message')
def handle_message(msg):
    """
    Receive a message and broadcast it back with the sender's ID.
    """
    print(f'Received message from {request.sid}: {msg}')
    # We now send a dictionary containing the message and the sender's ID.
    payload = {
        'msg': msg,
        'sid': request.sid 
    }
    # Broadcast the payload to all clients.
    send(payload, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', debug=True)
