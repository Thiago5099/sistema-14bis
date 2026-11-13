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

  // Validação no navegador (Bootstrap). Se estiver tudo certo, o formulário
  // é enviado normalmente (POST) para o Django; a validação final é do servidor.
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
      if (!form.checkValidity()) {
        evento.preventDefault();
        evento.stopPropagation();
      }
    });
  });

  // Modais de sucesso: o template marca com data-abrir quando o servidor
  // devolve a flag de sucesso (email_enviado / senha_alterada).
  document.querySelectorAll('.modal[data-abrir]').forEach((modal) => {
    bootstrap.Modal.getOrCreateInstance(modal).show();
  });

  // Ao fechar o modal: redireciona (ex.: nova senha -> login) ou limpa o formulário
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
