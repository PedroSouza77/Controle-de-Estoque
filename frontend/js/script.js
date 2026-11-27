
const API_URL = "/api/produtos";

let produtos = [];
let temporizadorMensagem;

const listaProdutos = document.getElementById("listaProdutos");
const produtoForm = document.getElementById("produtoForm");
const mensagem = document.getElementById("mensagem");

// Comunicação com a API
async function requisicao(url, opcoes = {}) {
    const resposta = await fetch(url, {
        ...opcoes,
        headers: {
            "Content-Type": "application/json",
            ...opcoes.headers
        }
    });

    const texto = await resposta.text();

    let dados = null;

    try {
        dados = texto ? JSON.parse(texto) : null;
    } catch {
        dados = null;
    }

    if (!resposta.ok) {
        throw new Error(
            dados?.erro ||
            dados?.mensagem ||
            "Erro na comunicação com o servidor."
        );
    }

    return dados;
}

// Carregar produtos
async function carregarProdutos() {
    try {
        const dados = await requisicao(API_URL);

        produtos = Array.isArray(dados)
            ? dados
            : dados.produtos || [];

        renderizarProdutos();

    } catch (erro) {
        listaProdutos.innerHTML = `
            <tr>
                <td colspan="6">Erro ao carregar produtos.</td>
            </tr>
        `;

        mostrarMensagem(erro.message, "erro");
    }
}

// Evitar inserção de HTML indevido
function escaparHTML(valor) {
    return String(valor ?? "").replace(/[&<>"']/g, caractere => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[caractere]);
}

// Exibir produtos na tabela
function renderizarProdutos() {
    const termo = document.getElementById("pesquisa")
        .value.toLowerCase();

    const filtrados = produtos.filter(produto =>
        String(produto.nome).toLowerCase().includes(termo)
    );

    if (filtrados.length === 0) {
        listaProdutos.innerHTML = `
            <tr>
                <td colspan="6">Nenhum produto encontrado.</td>
            </tr>
        `;
        return;
    }

    listaProdutos.innerHTML = filtrados.map(produto => `
        <tr>
            <td>${produto.id}</td>
            <td>${escaparHTML(produto.nome)}</td>
            <td>${escaparHTML(produto.descricao || "-")}</td>
            <td>${produto.quantidade}</td>
            <td>${Number(produto.preco).toLocaleString("pt-BR", {
                style: "currency",
                currency: "BRL"
            })}</td>
            <td>
                <button class="editar"
                    data-acao="editar" data-id="${produto.id}">
                    Editar
                </button>

                <button class="excluir"
                    data-acao="excluir" data-id="${produto.id}">
                    Excluir
                </button>
            </td>
        </tr>
    `).join("");
}

// Mensagens de sucesso e erro
function mostrarMensagem(texto, tipo = "sucesso") {
    clearTimeout(temporizadorMensagem);

    mensagem.textContent = texto;
    mensagem.className = tipo;

    temporizadorMensagem = setTimeout(() => {
        mensagem.textContent = "";
        mensagem.className = "";
    }, 3000);
}

// Abrir formulário
function abrirFormulario(produto = null) {
    produtoForm.reset();

    document.getElementById("produtoId").value =
        produto?.id || "";

    document.getElementById("nome").value =
        produto?.nome || "";

    document.getElementById("descricao").value =
        produto?.descricao || "";

    document.getElementById("quantidade").value =
        produto?.quantidade ?? "";

    document.getElementById("preco").value =
        produto?.preco ?? "";

    document.getElementById("formTitle").textContent =
        produto ? "Editar produto" : "Cadastrar produto";

    produtoForm.classList.remove("hidden");
}

// Fechar formulário
function fecharFormulario() {
    produtoForm.classList.add("hidden");
    produtoForm.reset();
}

// Cadastrar e editar
produtoForm.addEventListener("submit", async evento => {
    evento.preventDefault();

    const id = document.getElementById("produtoId").value;

    const nome = document.getElementById("nome").value.trim();
    const quantidadeTexto = document.getElementById("quantidade").value;
    const precoTexto = document.getElementById("preco").value;

    const quantidade = Number(quantidadeTexto);
    const preco = Number(precoTexto);

    if (!nome) {
        mostrarMensagem("Informe o nome do produto.", "erro");
        return;
    }

    if (quantidadeTexto === "" || !Number.isInteger(quantidade) || quantidade < 0) {
        mostrarMensagem("Informe uma quantidade inteira e não negativa.", "erro");
        return;
    }

    if (precoTexto === "" || !Number.isFinite(preco) || preco < 0) {
        mostrarMensagem("Informe um preço válido e não negativo.", "erro");
        return;
    }

    const produto = {
        nome,
        descricao: document.getElementById("descricao").value.trim(),
        quantidade,
        preco
    };

    try {
        if (id) {
            await requisicao(`${API_URL}/${id}`, {
                method: "PUT",
                body: JSON.stringify(produto)
            });

            mostrarMensagem("Produto atualizado com sucesso!");

        } else {
            await requisicao(API_URL, {
                method: "POST",
                body: JSON.stringify(produto)
            });

            mostrarMensagem("Produto cadastrado com sucesso!");
        }

        fecharFormulario();
        await carregarProdutos();

    } catch (erro) {
        mostrarMensagem(erro.message, "erro");
    }
});

// Editar e excluir
listaProdutos.addEventListener("click", async evento => {
    const botao = evento.target.closest("button[data-acao]");

    if (!botao) return;

    const id = botao.dataset.id;

    if (botao.dataset.acao === "editar") {
        const produto = produtos.find(item =>
            String(item.id) === id
        );

        if (produto) abrirFormulario(produto);
    }

    if (botao.dataset.acao === "excluir") {
        if (!confirm("Deseja realmente excluir este produto?")) {
            return;
        }

        try {
            await requisicao(`${API_URL}/${id}`, {
                method: "DELETE"
            });

            mostrarMensagem("Produto excluído com sucesso!");
            await carregarProdutos();

        } catch (erro) {
            mostrarMensagem(erro.message, "erro");
        }
    }
});

// Eventos dos botões
document.getElementById("novoProdutoBtn")
    .addEventListener("click", () => abrirFormulario());

document.getElementById("cancelarBtn")
    .addEventListener("click", fecharFormulario);

document.getElementById("pesquisa")
    .addEventListener("input", renderizarProdutos);

// Inicialização
carregarProdutos();
