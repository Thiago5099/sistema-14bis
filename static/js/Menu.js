/* ==========================================================================
   Layout base (Menu.js) abre e fecha o menu lateral (menu hamburger)
   Fecha com Esc, clicando fora do menu ou novamente no botão
   A animação é feita só com CSS
   ========================================================================== */
(function () {
  "use strict";

  var ABERTO = "base-aberto";
  var botao = document.getElementById("base-menu-btn");
  var menu = document.getElementById("base-menu");
  var fundo = document.getElementById("base-overlay");
  if (!botao || !menu || !fundo) return;

  function estaAberto() {
    return menu.classList.contains(ABERTO);
  }

  // moverFoco: só quando abre pelo teclado (evita moldura de foco no clique do mouse)
  function definir(aberto, moverFoco) {
    menu.classList.toggle(ABERTO, aberto);
    fundo.classList.toggle(ABERTO, aberto);
    botao.setAttribute("aria-expanded", aberto ? "true" : "false");
    botao.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
    if (aberto) {
      var link = menu.querySelector("a");
      if (link && moverFoco) link.focus({ preventScroll: true });
    } else {
      botao.focus({ preventScroll: true });
    }
  }

  botao.addEventListener("click", function (evento) {
    // evento.detail é 0 quando o "clique" veio do teclado (Enter ou Espaço)
    definir(!estaAberto(), evento.detail === 0);
  });
  fundo.addEventListener("click", function () { definir(false); });
  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape" && estaAberto()) definir(false);
  });
})();
