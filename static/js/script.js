 URL_API = "http://localhost:5000/dadosSensores"
 
 function atualizar() {
            fetch(URL_API)
                .then(response => response.json())
                .then(dados => {
                    document.getElementById("temperatura").textContent = dados.temperatura ?? "--";
                    document.getElementById("umidade").textContent = dados.umidade ?? "--";
                    document.getElementById("pressao").textContent = dados.pressao ?? "--";
                })
                .catch(() => {
                    document.getElementById("status").textContent = "Erro de Servidor!";
                });
        }
        atualizar();
        setInterval(atualizar, 2000);

document.addEventListener("DOMContentLoaded", () => {
    atualizar();
});