import type { Evento } from '@/models/eventos';

import { URL_API } from './config';

const SESION_INVALIDA = 4401;
const ESPERA_INICIAL = 1000;
const ESPERA_MAXIMA = 30_000;

/**
 * Abre el WebSocket de reportes y lo vuelve a abrir si se corta.
 * Devuelve una función para cerrarlo.
 */
export function escucharReportes(token: string, alEvento: (evento: Evento) => void): () => void {
  let socket: WebSocket | null = null;
  let reloj: ReturnType<typeof setTimeout> | undefined;
  let espera = ESPERA_INICIAL;
  let cerrado = false;

  function abrir() {
    socket = new WebSocket(`${URL_API.replace(/^http/, 'ws')}/ws/reportes`);
    // El token va en el primer mensaje, no en la URL, para que no quede en los registros.
    socket.onopen = () => socket?.send(JSON.stringify({ token }));
    socket.onmessage = ({ data }) => {
      const evento = leer(data);
      if (!evento || cerrado) return;
      if (evento.tipo === 'conectado') espera = ESPERA_INICIAL;
      alEvento(evento);
    };
    socket.onclose = ({ code }) => {
      if (cerrado || code === SESION_INVALIDA) return;
      // Cada intento espera el doble (1, 2, 4... hasta 30 s) para no saturar al servidor.
      reloj = setTimeout(abrir, espera);
      espera = Math.min(espera * 2, ESPERA_MAXIMA);
    };
  }

  abrir();
  return () => {
    cerrado = true;
    clearTimeout(reloj);
    socket?.close();
  };
}

function leer(datos: unknown): Evento | null {
  try {
    return JSON.parse(String(datos)) as Evento;
  } catch {
    return null;
  }
}
