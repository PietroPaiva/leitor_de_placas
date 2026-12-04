import type { ResultSetHeader } from 'mysql2';
import { pool } from '../db.js';

export async function obterOuCriar(placa: string): Promise<number> {
  const [resultado] = await pool.query<ResultSetHeader>(
    'INSERT INTO veiculos (placa) VALUES (?) ON DUPLICATE KEY UPDATE id = LAST_INSERT_ID(id)',
    [placa]
  );
  return resultado.insertId;
}