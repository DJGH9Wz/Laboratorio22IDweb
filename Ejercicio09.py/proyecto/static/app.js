document.getElementById("formEquipo").addEventListener("submit", function (e) {
    e.preventDefault();

    const data = {
        nombre: document.getElementById("nombre").value,
        ciudad: document.getElementById("ciudad").value,
        nivelAtaque: parseInt(document.getElementById("nivelAtaque").value),
        nivelDefensa: parseInt(document.getElementById("nivelDefensa").value)
    };

    fetch("/equipos", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(() => alert("Equipo registrado correctamente"));
});