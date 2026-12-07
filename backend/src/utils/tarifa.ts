const VALOR_HORA = 5;

export function calcularValor(minutos: number): number {
  return Math.ceil(minutos / 60) * VALOR_HORA;
}