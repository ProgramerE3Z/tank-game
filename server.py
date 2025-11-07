from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

# Stockage des tanks connectés : {id_joueur: {x, y, angle}}
joueurs = {}

@app.route("/")
def index():
    return render_template("index.html")

# Quand un joueur se connecte
@socketio.on('connect')
def connect():
    print("Un joueur vient de se connecter")

# Quand un joueur envoie sa position
@socketio.on('move')
def gerer_deplacement(data):
    """
    data = { "id": "abc123", "x": 100, "y": 200, "angle": 90 }
    """
    joueurs[data["id"]] = data
    emit("update", joueurs, broadcast=True)  # On renvoie tout à tout le monde

if __name__ == "__main__":
    try:
        print("Serveur démarré sur http://127.0.0.1:5000")
        socketio.run(app, host="0.0.0.0", port=5000)
    except KeyboardInterrupt:
        print("\nArrêt demandé — fermeture du serveur...")
