const fs = require('fs');
const path = require('path');
const express = require('express');
const sqlite3 = require('sqlite3').verbose();

const app = express();
const PORT = 3000;

app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

const db = new sqlite3.Database(path.join(__dirname, 'atelie.db'), (err) => {
  if (err) {
    console.error('Erro ao ligar à base de dados:', err.message);
    process.exit(1);
  }
});

function allSql(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.all(sql, params, (err, rows) => (err ? reject(err) : resolve(rows)));
  });
}

function runSql(sql, params = []) {
  return new Promise((resolve, reject) => {
    db.run(sql, params, function (err) {
      if (err) reject(err);
      else resolve({ lastID: this.lastID, changes: this.changes });
    });
  });
}

function execSql(sql) {
  return new Promise((resolve, reject) => {
    db.exec(sql, (err) => (err ? reject(err) : resolve()));
  });
}

async function iniciarBancoEServidor() {
  try {
    await runSql('PRAGMA foreign_keys = ON;');
    const schema = fs.readFileSync(path.join(__dirname, 'schema.sql'), 'utf8');
    await execSql(schema);

    app.listen(PORT, () => {
      console.log(`Servidor ativo em http://localhost:${PORT}`);
    });
  } catch (err) {
    console.error('Erro ao inicializar base de dados:', err.message);
    process.exit(1);
  }
}

// Listar artistas e clientes para os formulários
app.get('/api/apoio', async (req, res) => {
  try {
    const artistas = await allSql('SELECT id_artista, nome, contato FROM Artista ORDER BY nome');
    const clientes = await allSql('SELECT id_cliente, nome, contato FROM Cliente ORDER BY nome');
    res.json({ artistas, clientes });
  } catch (err) {
    res.status(500).json({ erro: err.message });
  }
});

// Cadastrar artista
app.post('/api/artistas', async (req, res) => {
  try {
    const nome = (req.body.nome || '').trim();
    const contato = (req.body.contato || '').trim();
    if (!nome || !contato) {
      return res.status(400).json({ erro: 'Nome e contato são obrigatórios.' });
    }

    const result = await runSql(
      'INSERT INTO Artista (nome, contato) VALUES (?, ?)',
      [nome, contato]
    );
    res.status(201).json({ id_artista: result.lastID });
  } catch (err) {
    res.status(400).json({ erro: err.message });
  }
});

// Cadastrar cliente
app.post('/api/clientes', async (req, res) => {
  try {
    const nome = (req.body.nome || '').trim();
    const contato = (req.body.contato || '').trim();
    if (!nome || !contato) {
      return res.status(400).json({ erro: 'Nome e contato são obrigatórios.' });
    }

    const result = await runSql(
      'INSERT INTO Cliente (nome, contato) VALUES (?, ?)',
      [nome, contato]
    );
    res.status(201).json({ id_cliente: result.lastID });
  } catch (err) {
    res.status(400).json({ erro: err.message });
  }
});

// Consultar obras com JOIN em Artista e filtros
app.get('/api/obras', async (req, res) => {
  try {
    const titulo = (req.query.titulo || '').trim();
    const status = (req.query.status || '').trim();

    const sql = `
      SELECT
        o.id_obra,
        o.titulo,
        o.ano_criacao,
        o.status,
        o.id_artista,
        o.id_venda,
        a.nome AS nome_artista
      FROM Obra o
      JOIN Artista a ON o.id_artista = a.id_artista
      WHERE (? = '' OR o.titulo LIKE ?)
        AND (? = '' OR o.status = ?)
      ORDER BY o.id_obra DESC
    `;

    const obras = await allSql(sql, [titulo, `%${titulo}%`, status, status]);
    res.json(obras);
  } catch (err) {
    res.status(500).json({ erro: err.message });
  }
});

// Cadastrar obra
app.post('/api/obras', async (req, res) => {
  try {
    const titulo = (req.body.titulo || '').trim();
    const anoCriacao = Number(req.body.ano_criacao);
    const status = (req.body.status || 'Disponível').trim();
    const idArtista = Number(req.body.id_artista);

    if (!titulo || !Number.isInteger(anoCriacao) || !Number.isInteger(idArtista) || idArtista <= 0) {
      return res.status(400).json({ erro: 'Dados da obra inválidos.' });
    }

    const sql = `
      INSERT INTO Obra (titulo, ano_criacao, status, id_artista)
      VALUES (?, ?, ?, ?)
    `;
    const result = await runSql(sql, [titulo, anoCriacao, status, idArtista]);
    res.status(201).json({ id_obra: result.lastID });
  } catch (err) {
    res.status(400).json({ erro: err.message });
  }
});

// Registrar venda e vincular obra(s) via Obra.id_venda
app.post('/api/vendas', async (req, res) => {
  try {
    const { data_venda, id_cliente, id_obra } = req.body;
    const clienteId = Number(id_cliente);
    const obrasIds = (Array.isArray(id_obra) ? id_obra : [id_obra])
      .map(Number)
      .filter((id) => Number.isInteger(id) && id > 0);

    if (!data_venda || !Number.isInteger(clienteId) || clienteId <= 0 || obrasIds.length === 0) {
      return res.status(400).json({ erro: 'Data, cliente e ao menos uma obra são obrigatórios.' });
    }

    await runSql('BEGIN TRANSACTION');

    const venda = await runSql(
      'INSERT INTO Venda (data_venda, id_cliente) VALUES (?, ?)',
      [data_venda, clienteId]
    );

    for (const obraId of obrasIds) {
      const atualizacao = await runSql(
        "UPDATE Obra SET id_venda = ?, status = 'Não disponível' WHERE id_obra = ?",
        [venda.lastID, obraId]
      );
      if (atualizacao.changes === 0) {
        throw new Error(`Obra com ID ${obraId} não encontrada.`);
      }
    }

    await runSql('COMMIT');
    res.status(201).json({ id_venda: venda.lastID });
  } catch (err) {
    await runSql('ROLLBACK').catch(() => {});
    res.status(400).json({ erro: err.message });
  }
});

// Registrar restauro e atualizar status da obra para 'Em restauração'
app.post('/api/restauracoes', async (req, res) => {
  try {
    const { data_rest, id_obra } = req.body;
    const obraId = Number(id_obra);

    if (!data_rest || !Number.isInteger(obraId) || obraId <= 0) {
      return res.status(400).json({ erro: 'Data do restauro e obra são obrigatórios.' });
    }

    await runSql('BEGIN TRANSACTION');
    const rest = await runSql(
      'INSERT INTO Restauracao (data_rest, id_obra) VALUES (?, ?)',
      [data_rest, obraId]
    );
    const atualizacao = await runSql(
      "UPDATE Obra SET status = 'Em restauração' WHERE id_obra = ?",
      [obraId]
    );
    if (atualizacao.changes === 0) {
      throw new Error(`Obra com ID ${obraId} não encontrada.`);
    }
    await runSql('COMMIT');
    res.status(201).json({ id_rest: rest.lastID });
  } catch (err) {
    await runSql('ROLLBACK').catch(() => {});
    res.status(400).json({ erro: err.message });
  }
});

// Consultar histórico de vendas e restauros com JOINs
app.get('/api/movimentacoes', async (req, res) => {
  try {
    const vendas = await allSql(`
      SELECT
        v.id_venda,
        v.data_venda,
        c.nome AS nome_cliente,
        COALESCE(GROUP_CONCAT(o.titulo, ', '), '-') AS titulos_obras
      FROM Venda v
      JOIN Cliente c ON v.id_cliente = c.id_cliente
      LEFT JOIN Obra o ON o.id_venda = v.id_venda
      GROUP BY v.id_venda, v.data_venda, c.nome
      ORDER BY v.id_venda DESC
    `);

    const restauracoes = await allSql(`
      SELECT
        r.id_rest,
        r.data_rest,
        o.titulo AS titulo_obra,
        a.nome AS nome_artista
      FROM Restauracao r
      JOIN Obra o ON r.id_obra = o.id_obra
      JOIN Artista a ON o.id_artista = a.id_artista
      ORDER BY r.id_rest DESC
    `);

    res.json({ vendas, restauracoes });
  } catch (err) {
    res.status(500).json({ erro: err.message });
  }
});

iniciarBancoEServidor();