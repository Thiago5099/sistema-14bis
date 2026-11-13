/* Turmas da aula: adicionar e remover linhas de turma */
const listaTurmas = document.getElementById("lista-turmas");
const botaoAdicionar = document.getElementById("adicionar-turma");

const iconeLixeira =
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" ' +
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    '<path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M19 6l-1 14H6L5 6"/>' +
    '<path d="M10 11v6"/><path d="M14 11v6"/></svg>';

function adicionarTurma() {
    const linha = document.createElement("div");
    linha.className = "turma-linha";

    const novaLista = listaTurmas.querySelector("select").cloneNode(true);
    novaLista.removeAttribute("id");
    novaLista.value = "";
    novaLista.setAttribute("aria-label", "Turma adicional");

    const botaoRemover = document.createElement("button");
    botaoRemover.type = "button";
    botaoRemover.className = "btn-remove";
    botaoRemover.setAttribute("aria-label", "Remover turma");
    botaoRemover.innerHTML = iconeLixeira;
    botaoRemover.addEventListener("click", function () {
        linha.remove();
    });

    linha.append(novaLista, botaoRemover);
    listaTurmas.append(linha);
}

botaoAdicionar.addEventListener("click", adicionarTurma);

/* Data da aula: limita o ano a 4 dígitos (impede valores como 20000) */
const dataAula = document.getElementById("data-aula");

if (dataAula) {
    dataAula.addEventListener("input", function () {
        const partes = dataAula.value.split("-");

        if (partes[0].length > 4) {
            partes[0] = partes[0].slice(0, 4);
            dataAula.value = partes.join("-");
        }
    });
}
