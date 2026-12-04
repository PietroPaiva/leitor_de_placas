import { obterOuCriar } from '../repositories/veiculos.repository.js';
import {
  buscarAberta,
  registrarEntrada,
  registrarSaida,
} from '../repositories/estadia.repository.js';

export type ResultadoAcesso = { placa: string; tipo: 'entrada' | 'saida' };

export async function processarAcesso(placa: string): Promise<ResultadoAcesso> {
  const veiculoId = await obterOuCriar(placa);
  const aberta = await buscarAberta(veiculoId);

  if (aberta) {
    await registrarSaida(aberta.id);
    return { placa, tipo: 'saida' };
  }

  await registrarEntrada(veiculoId);
  return { placa, tipo: 'entrada' };
}