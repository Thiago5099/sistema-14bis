(() => {
  'use strict';

  // Mostrar / ocultar senha (botão do olho)
  document.querySelectorAll('[data-toggle-senha]').forEach((botao) => {
    botao.addEventListener('click', () => {
      const campo = document.getElementById(botao.dataset.toggleSenha);
      const icone = botao.querySelector('.icon');
      const mostrar = campo.type === 'password';
      campo.type = mostrar ? 'text' : 'password';
      botao.setAttribute('aria-label', mostrar ? 'Ocultar senha' : 'Mostrar senha');
      icone.classList.toggle('icon-eye', !mostrar);
      icone.classList.toggle('icon-eye-off', mostrar);
    });
  });

  // Validação dos formulários (Bootstrap) + modal de sucesso
  document.querySelectorAll('form.needs-validation').forEach((form) => {
    const novaSenha = form.querySelector('#novaSenha');
    const confirmarSenha = form.querySelector('#confirmarSenha');
    const feedbackConfirmar = form.querySelector('#confirmarSenhaFeedback');

    const validarConfirmacao = () => {
      if (!novaSenha || !confirmarSenha) return;
      const diferente = confirmarSenha.value !== '' && novaSenha.value !== confirmarSenha.value;
      confirmarSenha.setCustomValidity(diferente ? 'As senhas não coincidem.' : '');
      feedbackConfirmar.textContent = diferente
        ? 'As senhas não coincidem.'
        : 'Digite novamente sua senha.';
    };

    if (novaSenha && confirmarSenha) {
      novaSenha.addEventListener('input', validarConfirmacao);
      confirmarSenha.addEventListener('input', validarConfirmacao);
    }

    form.addEventListener('submit', (evento) => {
      validarConfirmacao();
      form.classList.add('was-validated');

      // Formulário inválido: não envia
      if (!form.checkValidity()) {
        evento.preventDefault();
        return;
      }

      // TODO: integrar com o back-end (envio de e-mail / troca de senha).
      // Formulários com modal de sucesso só exibem o modal por enquanto.
      // O login (sem modal) é enviado de verdade ao Django.
      const seletorModal = form.dataset.modalSucesso;
      if (seletorModal) {
        evento.preventDefault();
        bootstrap.Modal.getOrCreateInstance(document.querySelector(seletorModal)).show();
      }
    });
  });

  // Ao fechar o modal: limpa o formulário ou redireciona
  document.querySelectorAll('.modal[data-redirecionar], .modal[data-limpar-form]').forEach((modal) => {
    modal.addEventListener('hidden.bs.modal', () => {
      if (modal.dataset.redirecionar) {
        window.location.href = modal.dataset.redirecionar;
        return;
      }
      const form = document.querySelector(modal.dataset.limparForm);
      if (form) {
        form.reset();
        form.classList.remove('was-validated');
      }
    });
  });
})();