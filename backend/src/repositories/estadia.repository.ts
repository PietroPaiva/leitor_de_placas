import type { RowDataPacket } from 'mysql2';
import { pool } from '../db.js';

export interface Estadia extends RowDataPacket {
  id: number;
  veiculo_id: number;
  entrada: Date;
  saida: Date | null;
}

export async function buscarAberta(veiculoId: number): Promise<Estadia | undefined> {
  const [linhas] = await pool.query<Estadia[]>(
    'SELECT id, veiculo_id, entrada, saida FROM estadias WHERE veiculo_id = ? AND saida IS NULL',
    [veiculoId]
  );
  return linhas[0];
}

export async function registrarEntrada(veiculoId: number): Promise<void> {
  await pool.query('INSERT INTO estadias (veiculo_id) VALUES (?)', [veiculoId]);
}

export async function registrarSaida(estadiaId: number): Promise<void> {
  await pool.query('UPDATE estadias SET saida = NOW() WHERE id = ?', [estadiaId]);
}

export interface EstadiaDetalhe extends RowDataPacket {
  id: number;
  placa: string;
  entrada: Date;
  saida: Date | null;
  minutos: number | null;
}

export async function listarEstadias(): Promise<EstadiaDetalhe[]> {
  const [linhas] = await pool.query<EstadiaDetalhe[]>(
    `SELECT e.id, v.placa, e.entrada, e.saida,
            TIMESTAMPDIFF(MINUTE, e.entrada, e.saida) AS minutos
     FROM estadias e
     JOIN veiculos v ON v.id = e.veiculo_id
     ORDER BY e.entrada DESC
     LIMIT 100`
  );
  return linhas;
}