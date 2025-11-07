const socket = io(); // On se connecte au serveur Socket.IO

// Générer un identifiant unique pour chaque joueur
const playerId = Math.random().toString(36).substring(2, 9);

// Position de départ du joueur
let tank = { id: playerId, x: 100, y: 100, angle: 0 };

// Canvas
const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

// Ecouter les touches du clavier
document.addEventListener("keydown", (event) => {
    const speed = 5;
    if (event.key === "ArrowUp") tank.y -= speed;
    if (event.key === "ArrowDown") tank.y += speed;
    if (event.key === "ArrowLeft") tank.x -= speed;
    if (event.key === "ArrowRight") tank.x += speed;
    
    // Envoyer la nouvelle position au serveur
    socket.emit("move", tank);
});

// Réception des positions de tous les joueurs
socket.on("update", (allPlayers) => {
    // Effacer l'écran
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Dessiner chaque tank
    for (let id in allPlayers) {
        const p = allPlayers[id];
        ctx.fillStyle = "green";
        ctx.fillRect(p.x, p.y, 30, 30); // Représente un tank en carré
    }
});
