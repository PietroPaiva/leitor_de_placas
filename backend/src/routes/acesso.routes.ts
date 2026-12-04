import { Router } from 'express';
import { placaValida } from '../utils/placa.js';
import { processarAcesso } from '../services/acesso.service.js';

export const acessoRouter = Router();

acessoRouter.post('/acesso', async (req, res) => {
  const placa = String(req.body?.placa ?? '').toUpperCase();

  if (!placaValida(placa)) {
    res.status(400).json({ erro: 'Placa inválida' });
    return;
  }

    const resultado = await processarAcesso(placa);
    res.json(resultado);
});