from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

joueurs = {}  # {id: {x, y, angle}}

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on('connect')
def connect():
    print("Un joueur vient de se connecter")

# 🟢 Quand un joueur se déconnecte
@socketio.on('disconnect')
def disconnect():
    print("Un joueur s'est déconnecté")
    # Trouver quel joueur correspond à cette connexion
    joueur_a_supprimer = None
    for player_id, data in joueurs.items():
        if data.get('sid') == request.sid:
            joueur_a_supprimer = player_id
            break

    # Si trouvé → on le retire
    if joueur_a_supprimer:
        del joueurs[joueur_a_supprimer]
        emit("update", joueurs, broadcast=True)

# 🟢 Quand un joueur envoie sa position
@socketio.on('move')
def gerer_deplacement(data):
    data["sid"] = request.sid
    joueurs[data["id"]] = data
    emit("update", joueurs, broadcast=True)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
