const msgEl = document.getElementById('mensagem');

function escapeHtml(valor) {
  return String(valor ?? '')
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

function mostrarMensagem(texto, erro = false) {
  if (!msgEl) return;
  msgEl.textContent = texto;
  msgEl.style.display = 'block';
  msgEl.style.backgroundColor = erro ? '#fde8e8' : '#e6f4ea';
  msgEl.style.color = erro ? '#9b1c1c' : '#1e4620';
}

async function fetchJsonSeguro(url, mensagemErro) {
  const res = await fetch(url);
  let dados = null;
  try {
    dados = await res.json();
  } catch {
    dados = null;
  }
  if (!res.ok) {
    throw new Error(dados?.erro || mensagemErro);
  }
  return dados;
}

async function carregarApoioEObras() {
  const filtroTitulo = document.getElementById('filtro-titulo')?.value ?? '';
  const filtroStatus = document.getElementById('filtro-status')?.value ?? '';

  const [apoio, obras] = await Promise.all([
    fetchJsonSeguro('/api/apoio', 'Erro ao carregar dados de apoio.'),
    fetchJsonSeguro(
      `/api/obras?titulo=${encodeURIComponent(filtroTitulo)}&status=${encodeURIComponent(filtroStatus)}`,
      'Erro ao carregar obras.'
    ),
  ]);

  const selectArtista = document.getElementById('select-artista');
  if (selectArtista) {
    selectArtista.innerHTML = (apoio.artistas ?? [])
      .map(
        (a) =>
          `<option value="${escapeHtml(a.id_artista)}">${escapeHtml(a.nome)}</option>`
      )
      .join('');
  }

  const selectCliente = document.getElementById('select-cliente');
  if (selectCliente) {
    selectCliente.innerHTML = (apoio.clientes ?? [])
      .map(
        (c) =>
          `<option value="${escapeHtml(c.id_cliente)}">${escapeHtml(c.nome)}</option>`
      )
      .join('');
  }

  const opcoesObras = (obras ?? [])
    .map(
      (o) =>
        `<option value="${escapeHtml(o.id_obra)}">${escapeHtml(o.titulo)} (${escapeHtml(o.status)})</option>`
    )
    .join('');

  const selectObraVenda = document.getElementById('select-obra-venda');
  if (selectObraVenda) selectObraVenda.innerHTML = opcoesObras;

  const selectObraRest = document.getElementById('select-obra-rest');
  if (selectObraRest) selectObraRest.innerHTML = opcoesObras;

  const tabelaObras = document.getElementById('tabela-obras');
  if (tabelaObras) {
    tabelaObras.innerHTML = (obras ?? [])
      .map(
        (o) => `
        <tr>
          <td>${escapeHtml(o.id_obra)}</td>
          <td>${escapeHtml(o.titulo)}</td>
          <td>${escapeHtml(o.ano_criacao ?? '-')}</td>
          <td>${escapeHtml(o.status)}</td>
          <td>${escapeHtml(o.nome_artista ?? '-')}</td>
        </tr>
      `
      )
      .join('');
  }
}

async function carregarMovimentacoes() {
  const { vendas = [], restauracoes = [] } = await fetchJsonSeguro(
    '/api/movimentacoes',
    'Erro ao carregar movimentações.'
  );

  const tabelaVendas = document.getElementById('tabela-vendas');
  if (tabelaVendas) {
    tabelaVendas.innerHTML = vendas
      .map((v) => {
        const obrasTexto = Array.isArray(v.obras)
          ? v.obras.join(', ')
          : (v.titulos_obras ?? v.titulo_obra ?? '-');

        return `
          <tr>
            <td>${escapeHtml(v.id_venda)}</td>
            <td>${escapeHtml(v.data_venda)}</td>
            <td>${escapeHtml(v.nome_cliente)}</td>
            <td>${escapeHtml(obrasTexto)}</td>
          </tr>
        `;
      })
      .join('');
  }

  const tabelaRestauracoes = document.getElementById('tabela-restauracoes');
  if (tabelaRestauracoes) {
    tabelaRestauracoes.innerHTML = restauracoes
      .map(
        (r) => `
        <tr>
          <td>${escapeHtml(r.id_rest)}</td>
          <td>${escapeHtml(r.data_rest)}</td>
          <td>${escapeHtml(r.titulo_obra)}</td>
          <td>${escapeHtml(r.nome_artista ?? '-')}</td>
        </tr>
      `
      )
      .join('');
  }
}

async function atualizarTudo() {
  try {
    await Promise.all([carregarApoioEObras(), carregarMovimentacoes()]);
  } catch (err) {
    mostrarMensagem(err.message || 'Erro ao atualizar os dados da tela.', true);
  }
}

function ligarFormulario(idForm, url, msgSucesso) {
  const form = document.getElementById(idForm);
  if (!form) return;

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const dados = Object.fromEntries(new FormData(event.target).entries());

    try {
      const res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dados),
      });

      let corpo = {};
      try {
        corpo = await res.json();
      } catch {
        corpo = {};
      }

      if (!res.ok) {
        mostrarMensagem(corpo.erro || 'Erro ao guardar registo.', true);
        return;
      }

      event.target.reset();
      mostrarMensagem(msgSucesso);
      await atualizarTudo();
    } catch {
      mostrarMensagem('Falha de comunicação com o servidor.', true);
    }
  });
}

ligarFormulario('form-artista', '/api/artistas', 'Artista registado com sucesso.');
ligarFormulario('form-cliente', '/api/clientes', 'Cliente registado com sucesso.');
ligarFormulario('form-obra', '/api/obras', 'Obra registada com sucesso.');
ligarFormulario('form-venda', '/api/vendas', 'Venda registada e estado da obra atualizado.');
ligarFormulario('form-restauracao', '/api/restauracoes', 'Restauro registado e estado da obra atualizado.');

document.getElementById('form-filtro')?.addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    await carregarApoioEObras();
  } catch (err) {
    mostrarMensagem(err.message || 'Erro ao filtrar obras.', true);
  }
});

atualizarTudo();
