/* ==========================================================================
   Tela de registrar presença dos alunos  (diario)
   Só uma proteção pra evitar enviar o formulário duas vezes com cliques
   repetidos em "Salvar Registro". Os radios funcionam sem JavaScript
   ========================================================================== */
(function () {
  "use strict";

  var form = document.getElementById("rp-form");
  if (!form) return;

  var botao = form.querySelector("button[type=submit]");
  if (!botao) return;

  form.addEventListener("submit", function () {
    botao.disabled = true;
  });

  // Ao voltar pelo navegador, a página pode vir do cache com o botão travado.
  window.addEventListener("pageshow", function (evento) {
    if (evento.persisted) botao.disabled = false;
  });
})();
  