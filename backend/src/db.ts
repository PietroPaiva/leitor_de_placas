import mysql from 'mysql2/promise';

function env(nome: string): string {
  const valor = process.env[nome];
  if (!valor) throw new Error(`Variável ${nome} não definida no .env`);
  return valor;
}

export const pool = mysql.createPool({
  host: env('DB_HOST'),
  user: env('DB_USER'),
  password: env('DB_PASSWORD'),
  database: env('DB_NAME'),
});