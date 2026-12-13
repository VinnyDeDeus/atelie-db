const fs = require('fs');
const path = require('path');
const sqlite3 = require('sqlite3').verbose();

const dbPath = path.join(__dirname, 'atelie.db');
const schemaPath = path.join(__dirname, 'schema.sql');
const seedPath = path.join(__dirname, 'seed.sql');

if (fs.existsSync(dbPath)) {
  fs.unlinkSync(dbPath);
}

const db = new sqlite3.Database(dbPath, (err) => {
  if (err) {
    console.error('Erro ao criar/abrir atelie.db:', err.message);
    process.exit(1);
  }
});

const schema = fs.readFileSync(schemaPath, 'utf8');
const seed = fs.readFileSync(seedPath, 'utf8');

function encerrarComErro(mensagem, erro) {
  console.error(mensagem, erro.message);
  db.close(() => process.exit(1));
}

db.exec(schema, (err) => {
  if (err) {
    encerrarComErro('Erro ao executar schema.sql:', err);
    return;
  }

  db.exec(seed, (err2) => {
    if (err2) {
      encerrarComErro('Erro ao executar seed.sql:', err2);
      return;
    }

    db.close((closeErr) => {
      if (closeErr) {
        console.error('Erro ao fechar a conexão com o banco:', closeErr.message);
        process.exit(1);
      }
      console.log('Banco criado e populado com sucesso!');
    });
  });
});
