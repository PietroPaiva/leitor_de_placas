import express from 'express';
import { pool } from './db.js';
import { acessoRouter } from './routes/acesso.routes.js';
import { estadiasRouter } from './routes/estadias.routes.js';
import cors from 'cors';


export const app = express();

app.use(express.json());
app.use(cors());

app.get('/health', async (_req, res) => {
  const [linhas] = await pool.query('SELECT 1 AS ok');
  res.json(linhas);
});

app.use(estadiasRouter);

app.use(acessoRouter);