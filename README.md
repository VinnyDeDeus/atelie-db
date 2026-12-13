# Ateliê de Arte — Sistema de Banco de Dados

Aplicação web full-stack desenvolvida em **Node.js**, **Express** e **SQLite** para gerenciar artistas, clientes, obras de arte, vendas e restaurações de um ateliê de arte.

---

## Estrutura do Projeto

* `schema.sql` — Definição das tabelas (`Artista`, `Cliente`, `Venda`, `Obra`, `Restauracao`), chaves primárias, chaves estrangeiras e `PRAGMA foreign_keys = ON`.
* `seed.sql` — Carga inicial de dados de exemplo para artistas, clientes, obras, vendas e restaurações.
* `setup.js` — Script para recriar (`atelie.db`) e popular o banco de dados do zero a partir de `schema.sql` e `seed.sql`.
* `server.js` — Servidor Express e API REST conectada ao SQLite (`atelie.db`).
* `atelie.db` — Base de dados utilizada no sistema.
* `public/index.html` — Interface web para cadastros, registro de vendas/restaurações, filtros e listagens.
* `public/app.js` — Lógica do front-end para consumo da API e atualização dinâmica das tabelas e selects.

---

## Pré-requisitos

* **Node.js** (versão 18 ou superior recomendada)
* Dependências npm: `express` e `sqlite3`

---

## Como Executar

1. **Instale as dependências:**

   ```bash
   npm install express sqlite3

2. **Crie e popule o banco de dados (se atelie.db não estiver presente):**

   ```bash
   node setup.js

3. **Inicie o servidor:**

   ```bash
   node server.js

4. **Acesse no navegador:**

   Abra http://localhost:3000
