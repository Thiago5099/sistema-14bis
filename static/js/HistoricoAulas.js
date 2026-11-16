// Dados mockados baseados no Figma
const aulasMockadas = [
  {
    id: 1,
    data: "25/11/2024",
    dataISO: "2024-11-25",
    curso: "PPL",
    disciplina: "Navegação Aérea",
    turma: "PPL-2024-1",
    conteudo: "Introdução à Navegação Aérea"
  },
  {
    id: 2,
    data: "22/11/2024",
    dataISO: "2024-11-22",
    curso: "PPL",
    disciplina: "Teoria de Voo",
    turma: "PPL-2024-1",
    conteudo: "Forças aerodinâmicas e superfícies de comando."
  },
  {
    id: 3,
    data: "20/11/2024",
    dataISO: "2024-11-20",
    curso: "PPL",
    disciplina: "Meteorologia",
    turma: "PPL-2024-1",
    conteudo: "Cálculo de Posição."
  },
  {
    id: 4,
    data: "17/11/2024",
    dataISO: "2024-11-17",
    curso: "PPL",
    disciplina: "Princípios de Voo",
    turma: "PPL-2024-1",
    conteudo: "Aerodinâmica básica."
  },
  {
    id: 5,
    data: "14/11/2024",
    dataISO: "2024-11-14",
    curso: "PPL",
    disciplina: "Regulamentos Aéreos",
    turma: "PPL-2024-1",
    conteudo: "Regras de Voo (IFR/VFR) e suas aplicações na navegação aérea."
  }
];

// Configuração de Paginação e Estado
const LIMITE_POR_PAGINA = 5;
let paginaAtual = 1;
let dadosFiltradosAtuais = [...aulasMockadas];

// Elementos do DOM
const tabelaCorpo = document.getElementById("tabelaCorpo");
const contadorRegistros = document.getElementById("contadorRegistros");
const paginacaoContainer = document.getElementById("paginacaoContainer");
const formFiltros = document.getElementById("formFiltros");
const btnLimpar = document.getElementById("btnLimpar");
const comboWrappers = document.querySelectorAll(".combo-wrapper");

// Retorna o valor real de um filtro (ignora "Todos" / "Todas")
function obterValorFiltro(idInput, textoPadrao) {
  const valor = document.getElementById(idInput).value.trim();
  return valor.toLowerCase() === textoPadrao.toLowerCase() ? "" : valor;
}

// Obtém as opções únicas disponíveis baseadas nos outros filtros já aplicados
function obterOpcoesContextuais(campoAlvo) {
  const cursoAtivo = campoAlvo === "curso" ? "" : obterValorFiltro("filtroCurso", "Todos");
  const discAtiva = campoAlvo === "disciplina" ? "" : obterValorFiltro("filtroDisciplina", "Todas");
  const turmaAtiva = campoAlvo === "turma" ? "" : obterValorFiltro("filtroTurma", "Todas");

  const itensCompativeis = aulasMockadas.filter((aula) => {
    const bateCurso = !cursoAtivo || aula.curso.toLowerCase().includes(cursoAtivo.toLowerCase());
    const bateDisc = !discAtiva || aula.disciplina.toLowerCase().includes(discAtiva.toLowerCase());
    const bateTurma = !turmaAtiva || aula.turma.toLowerCase().includes(turmaAtiva.toLowerCase());
    return bateCurso && bateDisc && bateTurma;
  });

  return [...new Set(itensCompativeis.map((item) => item[campoAlvo]))];
}

// Monta e atualiza a lista suspensa de cada campo de pesquisa
function atualizarDropdown(wrapper, termoDigitado = "") {
  const campo = wrapper.dataset.field;
  const textoPadrao = wrapper.dataset.default;
  const ul = wrapper.querySelector(".combo-dropdown");
  const opcoesBase = obterOpcoesContextuais(campo);

  const termoLimpo = termoDigitado.trim().toLowerCase();
  const opcoesFiltradas = termoLimpo === ""
    ? opcoesBase
    : opcoesBase.filter((op) => op.toLowerCase().includes(termoLimpo));

  let html = `<li class="combo-item" data-value="${textoPadrao}">${textoPadrao}</li>`;

  if (opcoesFiltradas.length > 0) {
    html += opcoesFiltradas
      .map((op) => `<li class="combo-item" data-value="${op}">${op}</li>`)
      .join("");
  } else {
    html += `<li class="combo-item-empty">Nenhuma sugestão encontrada</li>`;
  }

  ul.innerHTML = html;
}

// Configura o comportamento dos campos livres (Curso, Disciplina e Turma)
function inicializarComboboxes() {
  comboWrappers.forEach((wrapper) => {
    const input = wrapper.querySelector(".combo-input");
    const dropdown = wrapper.querySelector(".combo-dropdown");
    const textoPadrao = wrapper.dataset.default;

    // Ao clicar/focar: limpa o "Todos"/"Todas" para liberar a digitação e mostra todas as opções
    input.addEventListener("focus", () => {
      comboWrappers.forEach((w) => w.classList.remove("open"));
      if (input.value.trim().toLowerCase() === textoPadrao.toLowerCase()) {
        input.value = "";
      }
      atualizarDropdown(wrapper, input.value);
      wrapper.classList.add("open");
    });

    // Enquanto digita: filtra a lista em tempo real e atualiza a tabela dinamicamente
    input.addEventListener("input", () => {
      atualizarDropdown(wrapper, input.value);
      wrapper.classList.add("open");
      aplicarFiltros();
    });

    // Ao selecionar um item da lista suspensa
    dropdown.addEventListener("mousedown", (evento) => {
      const itemClicado = evento.target.closest(".combo-item");
      if (!itemClicado) return;

      input.value = itemClicado.dataset.value;
      wrapper.classList.remove("open");
      aplicarFiltros();
    });

    // Ao sair do campo: se estiver vazio, aplica "Todos"/"Todas" automaticamente
    input.addEventListener("blur", () => {
      setTimeout(() => {
        if (input.value.trim() === "") {
          input.value = textoPadrao;
        }
        wrapper.classList.remove("open");
      }, 150);
    });
  });
}

// Renderiza a tabela respeitando o limite máximo de 5 registros por página
function renderizarTabela() {
  const totalRegistros = dadosFiltradosAtuais.length;

  if (totalRegistros === 0) {
    tabelaCorpo.innerHTML = `
      <tr>
        <td colspan="6" class="text-center py-4 text-muted">
          Nenhum registro de aula encontrado para os filtros selecionados.
        </td>
      </tr>
    `;
    contadorRegistros.textContent = "Mostrando 0 de 0 registros";
    renderizarPaginacao(0);
    return;
  }

  const totalPaginas = Math.ceil(totalRegistros / LIMITE_POR_PAGINA);
  if (paginaAtual > totalPaginas) paginaAtual = totalPaginas;

  const indiceInicio = (paginaAtual - 1) * LIMITE_POR_PAGINA;
  const indiceFim = Math.min(indiceInicio + LIMITE_POR_PAGINA, totalRegistros);
  const itensPagina = dadosFiltradosAtuais.slice(indiceInicio, indiceFim);

  tabelaCorpo.innerHTML = itensPagina
    .map(
      (aula) => `
      <tr>
        <td>${aula.id}</td>
        <td>${aula.data}</td>
        <td>${aula.curso}</td>
        <td>${aula.disciplina}</td>
        <td class="turma-col">${aula.turma}</td>
        <td>${aula.conteudo}</td>
      </tr>
    `
    )
    .join("");

  contadorRegistros.textContent = `Mostrando ${indiceInicio + 1} a ${indiceFim} de ${totalRegistros} registros`;
  renderizarPaginacao(totalPaginas);
}

// Gera os botões de paginação dinamicamente
function renderizarPaginacao(totalPaginas) {
  if (totalPaginas <= 0) {
    paginacaoContainer.innerHTML = "";
    return;
  }

  let botoesHTML = `
    <li class="page-item ${paginaAtual === 1 ? "disabled" : ""}">
      <button class="page-link" type="button" data-page="${paginaAtual - 1}" aria-label="Anterior">
        <i class="bi bi-chevron-left"></i>
      </button>
    </li>
  `;

  for (let i = 1; i <= totalPaginas; i++) {
    botoesHTML += `
      <li class="page-item ${i === paginaAtual ? "active" : ""}">
        <button class="page-link" type="button" data-page="${i}">${i}</button>
      </li>
    `;
  }

  botoesHTML += `
    <li class="page-item ${paginaAtual === totalPaginas ? "disabled" : ""}">
      <button class="page-link" type="button" data-page="${paginaAtual + 1}" aria-label="Próximo">
        <i class="bi bi-chevron-right"></i>
      </button>
    </li>
  `;

  paginacaoContainer.innerHTML = botoesHTML;
}

// Filtra os registros com base nos campos digitados ou selecionados
function aplicarFiltros() {
  const cursoFiltro = obterValorFiltro("filtroCurso", "Todos").toLowerCase();
  const discFiltro = obterValorFiltro("filtroDisciplina", "Todas").toLowerCase();
  const turmaFiltro = obterValorFiltro("filtroTurma", "Todas").toLowerCase();
  const dataInicial = document.getElementById("dataInicial").value;
  const dataFinal = document.getElementById("dataFinal").value;

  dadosFiltradosAtuais = aulasMockadas.filter((aula) => {
    const bateCurso = !cursoFiltro || aula.curso.toLowerCase().includes(cursoFiltro);
    const bateDisc = !discFiltro || aula.disciplina.toLowerCase().includes(discFiltro);
    const bateTurma = !turmaFiltro || aula.turma.toLowerCase().includes(turmaFiltro);
    const bateDataIni = !dataInicial || aula.dataISO >= dataInicial;
    const bateDataFim = !dataFinal || aula.dataISO <= dataFinal;

    return bateCurso && bateDisc && bateTurma && bateDataIni && bateDataFim;
  });

  paginaAtual = 1;
  renderizarTabela();
}

// Reseta todos os campos (Curso, Disciplina, Turma e Datas) e restaura a tabela completa
function limparFiltros() {
  document.getElementById("filtroCurso").value = "Todos";
  document.getElementById("filtroDisciplina").value = "Todas";
  document.getElementById("filtroTurma").value = "Todas";
  document.getElementById("dataInicial").value = "";
  document.getElementById("dataFinal").value = "";

  comboWrappers.forEach((w) => w.classList.remove("open"));

  dadosFiltradosAtuais = [...aulasMockadas];
  paginaAtual = 1;
  renderizarTabela();
}

// Eventos de clique na paginação, no botão Buscar e no botão Limpar
paginacaoContainer.addEventListener("click", (evento) => {
  const botao = evento.target.closest(".page-link");
  if (!botao) return;

  const novaPagina = Number(botao.dataset.page);
  if (novaPagina && novaPagina !== paginaAtual) {
    paginaAtual = novaPagina;
    renderizarTabela();
  }
});

formFiltros.addEventListener("submit", (evento) => {
  evento.preventDefault();
  aplicarFiltros();
});

btnLimpar.addEventListener("click", limparFiltros);

// Inicialização ao carregar a tela
document.addEventListener("DOMContentLoaded", () => {
  inicializarComboboxes();
  renderizarTabela();
});