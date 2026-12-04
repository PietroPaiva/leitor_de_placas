import { Router } from 'express';
import { listarEstadias } from '../repositories/estadia.repository.js';

export const estadiasRouter = Router();

estadiasRouter.get('/estadias', async (_req, res) => {
  res.json(await listarEstadias());
});