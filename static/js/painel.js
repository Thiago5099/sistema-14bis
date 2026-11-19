/* Contagem animada dos números dos cards.
   Para vir de uma API, troque os valores do atributo data-valor no HTML pelos dados do back-end. */
document.addEventListener('DOMContentLoaded', function () {

  function animarContador(el, alvo, duracao) {
    const inicio = performance.now();
    function passo(agora) {
      const progresso = Math.min((agora - inicio) / duracao, 1);
      el.textContent = Math.round(alvo * progresso);
      if (progresso < 1) requestAnimationFrame(passo);
    }
    requestAnimationFrame(passo);
  }

  document.querySelectorAll('.stat-value').forEach(function (el) {
    animarContador(el, Number(el.dataset.valor), 900);
  });
});