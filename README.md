# Ateliê de Arte — Sistema de Banco de Dados

Aplicação web full-stack desenvolvida em **Node.js**, **Express** e **SQLite** para gerenciar artistas, clientes, obras de arte, vendas e restaurações de um ateliê/galeria, acompanhada de modelagem conceitual e lógica alinhada à notação do brModelo[cite: 1, 2, 3, 4, 5, 6].

---

## Modelo de Dados e Regras de Negócio

O projeto segue a leitura cruzada de cardinalidades do brModelo, sem chaves estrangeiras no diagrama conceitual e com referências explícitas no modelo lógico[cite: 1, 3, 4, 5, 6]:

* **`Artista (1,1) — cria — (1,n) Obra`:** toda obra possui um artista responsável (`id_artista` obrigatório em `Obra`)[cite: 1, 3, 4, 6].
* **`Cliente (1,1) — realiza — (1,n) Venda`:** toda venda é feita por um cliente (`id_cliente` obrigatório em `Venda`)[cite: 1, 3, 4, 6].
* **`Obra (1,n) — inclue — (0,1) Venda`:** cada venda pode incluir uma ou mais obras, e cada obra pode estar vinculada a no máximo uma venda (`id_venda` em `Obra`, permitindo `NULL` enquanto não vendida)[cite: 4, 6].
* **`Obra (1,1) — passa por — (0,n) Restauracao`:** cada registro de restauração pertence a uma obra (`id_obra` em `Restauracao`), e uma obra pode passar por zero ou várias restaurações[cite: 1, 3, 4, 6].

---

## Estrutura do Projeto

* `schema.sql` — Definição das tabelas (`Artista`, `Cliente`, `Venda`, `Obra`, `Restauracao`), chaves primárias, chaves estrangeiras e `PRAGMA foreign_keys = ON`.
* `seed.sql` — Carga inicial de dados de exemplo para artistas, clientes, obras, vendas e restaurações.
* `setup.js` — Script para recriar (`atelie.db`) e popular o banco de dados do zero a partir de `schema.sql` e `seed.sql`.
* `server.js` — Servidor Express e API REST conectada ao SQLite (`atelie.db`).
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

2. **Crie e popule o banco de dados (atelie.db):**

   ```bash
   node setup.js

3. **Inicie o servidor:**

   ```bash
   node server.js

4. **Acesse no navegador:**

   Abra http://localhost:3000
