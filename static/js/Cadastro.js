
/*
 * Controla o formulário de cadastro.
 *
 * Responsabilidades:
 * - Exibir os campos conforme o tipo de cadastro selecionado.
 * - Desabilitar os campos que não pertencem ao tipo escolhido.
 * - Verificar se a senha e sua confirmação possuem o mesmo valor.
 * - Aplicar a máscara 000.000.000-00 ao CPF enquanto ele é digitado.
 * - Permitir somente números no CANAC.
 */

// Compara as senhas de um grupo e informa ao navegador quando os valores são diferentes.
function registrarConferenciaDeSenhas(idSenha, idConfirmacao) {
    const senha = document.getElementById(idSenha);
    const confirmarSenha = document.getElementById(idConfirmacao);

    // Registra a validação somente quando os dois campos estão disponíveis.
    if (!senha || !confirmarSenha) {
        return;
    }

    function conferirSenhas() {
        const senhasCoincidem = senha.value === confirmarSenha.value;

        confirmarSenha.setCustomValidity(
            senhasCoincidem ? "" : "As senhas não coincidem."
        );
    }

    senha.addEventListener("input", conferirSenhas);
    confirmarSenha.addEventListener("input", conferirSenhas);
}

// Professores e administradores possuem campos de senha separados.
registrarConferenciaDeSenhas("prof-senha", "prof-confirmar-senha");
registrarConferenciaDeSenhas("adm-senha", "adm-confirmar-senha");

// Remove tudo que não for número e aplica a máscara 000.000.000-00.
function formatarCpf(valor) {
    return valor
        .replace(/\D/g, "")
        .slice(0, 11)
        .replace(/(\d{3})(\d)/, "$1.$2")
        .replace(/(\d{3})(\d)/, "$1.$2")
        .replace(/(\d{3})(\d{1,2})$/, "$1-$2");
}

// Formata o CPF a cada alteração, inclusive quando o valor é colado.
const cpf = document.getElementById("cpf");

if (cpf) {
    cpf.addEventListener("input", () => {
        cpf.value = formatarCpf(cpf.value);
    });
}

// Mantém somente os números digitados ou colados no CANAC.
const canac = document.getElementById("canac");

if (canac) {
    canac.addEventListener("input", () => {
        canac.value = canac.value.replace(/\D/g, "");
    });
}

// Referências aos elementos responsáveis pelos campos condicionais.
const tipo = document.getElementById("tipo");
const camposAluno = document.getElementById("campos-aluno");
const camposProfessor = document.getElementById("campos-professor");
const camposAdministrador = document.getElementById("campos-administrador");

// Exibe ou oculta um grupo e habilita ou desabilita seus campos.
function mostrarGrupo(grupo, exibir) {
    grupo.hidden = !exibir;

    grupo.querySelectorAll("input, select").forEach((campo) => {
        campo.disabled = !exibir;
    });
}

// Atualiza os campos exibidos conforme o tipo de cadastro selecionado.
function atualizarFormulario() {
    mostrarGrupo(camposAluno, tipo.value === "aluno");
    mostrarGrupo(camposProfessor, tipo.value === "professor");
    mostrarGrupo(camposAdministrador, tipo.value === "administrador");
}

// Inicializa o comportamento dos campos condicionais.
if (tipo && camposAluno && camposProfessor && camposAdministrador) {
    tipo.addEventListener("change", atualizarFormulario);

    // Define os grupos exibidos assim que a página é carregada.
    atualizarFormulario();
}
