  import { Router } from 'express';
  import { listarEstadias } from '../repositories/estadia.repository.js';
  import { calcularValor } from '../utils/tarifa.js';

  export const estadiasRouter = Router();

estadiasRouter.get('/estadias', async (_req, res) => {
  const estadias = await listarEstadias();
  const comValor = estadias.map((e) => ({
    ...e,
    valor: e.minutos != null ? calcularValor(Number(e.minutos)) : null,
  }));
  res.json(comValor);
});