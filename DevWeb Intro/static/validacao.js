
/* ==========================================
   RESTAURANTE DO OTTO
   Funcionalidades JavaScript
========================================== */

document.addEventListener('DOMContentLoaded', function () {

    // ======================================
    // 1. VALIDAÇÃO DO FORMULÁRIO DE RESERVAS
    // ======================================

    const formReserva = document.getElementById('formReserva');

    if (formReserva) {

        const campoNome = document.getElementById('nome');
        const campoTelefone = document.getElementById('telefone');
        const campoData = document.getElementById('data');

        // Retorna a data atual no formato YYYY-MM-DD
        function obterDataAtual() {
            const hoje = new Date();

            const ano = hoje.getFullYear();
            const mes = String(hoje.getMonth() + 1).padStart(2, '0');
            const dia = String(hoje.getDate()).padStart(2, '0');

            return `${ano}-${mes}-${dia}`;
        }

        // Impede a seleção de datas anteriores
        if (campoData) {
            campoData.min = obterDataAtual();
        }

        // Validação antes do envio ao Flask
        formReserva.addEventListener('submit', function (event) {

            const nome = campoNome.value.trim();
            const telefone = campoTelefone.value.replace(/\D/g, '');
            const dataReserva = campoData.value;

            // Validação do nome
            if (nome.length < 3) {
                event.preventDefault();

                alert('Por favor, informe seu nome completo.');
                campoNome.focus();
                return;
            }

            // Validação do telefone
            if (telefone.length !== 10 && telefone.length !== 11) {
                event.preventDefault();

                alert('Informe um telefone válido com DDD.');
                campoTelefone.focus();
                return;
            }

            // Validação da data
            const hoje = obterDataAtual();
            campoData.min = hoje;

            if (!dataReserva || dataReserva < hoje) {
                event.preventDefault();

                alert('Escolha uma data válida para sua reserva.');
                campoData.focus();
                return;
            }

            // Se estiver tudo correto, o formulário
            // será enviado normalmente ao Flask.
            // O Python validará e salvará os dados no SQLite.

        });
    }

    // ======================================
    // 2. FILTROS DO CARDÁPIO
    // ======================================

    const filtrosCardapio = document.getElementById('filtrosCardapio');
    const secoesCardapio = document.querySelectorAll('.menu-section');

    if (filtrosCardapio) {

        const botoesFiltro = filtrosCardapio.querySelectorAll(
            'button[data-filtro]'
        );

        // Mostra somente a categoria selecionada
        function filtrarCardapio(categoria) {

            secoesCardapio.forEach(function (secao) {

                const mostrar =
                    categoria === 'todos' ||
                    secao.dataset.categoria === categoria;

                secao.classList.toggle('d-none', !mostrar);
            });

            // Atualiza a aparência dos botões
            botoesFiltro.forEach(function (botao) {

                const ativo = botao.dataset.filtro === categoria;

                botao.classList.toggle('btn-warning', ativo);
                botao.classList.toggle('btn-outline-dark', !ativo);
                botao.classList.toggle('active', ativo);

                botao.setAttribute('aria-pressed', String(ativo));
            });
        }

        // Eventos dos botões
        botoesFiltro.forEach(function (botao) {

            botao.addEventListener('click', function () {
                filtrarCardapio(botao.dataset.filtro);
            });
        });

        // Navegação pelas categorias do dropdown
        function verificarAncora() {

            const categoria = window.location.hash.replace('#', '');

            const categoriasValidas = [
                'entradas',
                'pratos',
                'sobremesas'
            ];

            if (categoriasValidas.includes(categoria)) {

                filtrarCardapio('todos');

                const secao = document.getElementById(categoria);

                if (secao) {
                    secao.scrollIntoView({
                        block: 'start'
                    });
                }
            }
        }

        // Verifica a categoria ao carregar a página
        verificarAncora();

        // Atualiza quando a âncora mudar
        window.addEventListener('hashchange', verificarAncora);
    }

});
