import { afterEach, beforeEach, describe, expect, it, jest } from '@jest/globals';

import type { Evento } from '@/models/eventos';

import { escucharReportes } from '../tiempoReal';

class SocketFalso {
  static abiertos: SocketFalso[] = [];
  onopen?: () => void;
  onmessage?: (mensaje: { data: string }) => void;
  onclose?: (cierre: { code: number }) => void;
  enviados: string[] = [];
  cerrado = false;

  constructor(readonly url: string) {
    SocketFalso.abiertos.push(this);
  }

  send(texto: string) {
    this.enviados.push(texto);
  }

  close() {
    this.cerrado = true;
    this.onclose?.({ code: 1000 });
  }
}

const original = globalThis.WebSocket;
const ultimo = () => SocketFalso.abiertos[SocketFalso.abiertos.length - 1];

beforeEach(() => {
  jest.useFakeTimers();
  SocketFalso.abiertos = [];
  globalThis.WebSocket = SocketFalso as unknown as typeof WebSocket;
});

afterEach(() => {
  jest.useRealTimers();
  globalThis.WebSocket = original;
});

describe('escucharReportes', () => {
  it('envía el token como primer mensaje y no en la URL', () => {
    escucharReportes('abc', () => {});
    ultimo().onopen?.();

    expect(ultimo().url).toMatch(/^ws:\/\/.*\/ws\/reportes$/);
    expect(ultimo().enviados).toEqual(['{"token":"abc"}']);
  });

  it('entrega los eventos e ignora lo que no es JSON', () => {
    const recibidos: Evento[] = [];
    escucharReportes('abc', (evento) => recibidos.push(evento));

    ultimo().onmessage?.({ data: '{"tipo":"reporte_retirado","id":"1"}' });
    ultimo().onmessage?.({ data: 'basura' });

    expect(recibidos).toEqual([{ tipo: 'reporte_retirado', id: '1' }]);
  });

  it('se reconecta esperando cada vez más', () => {
    escucharReportes('abc', () => {});

    ultimo().onclose?.({ code: 1006 });
    jest.advanceTimersByTime(1000);
    expect(SocketFalso.abiertos).toHaveLength(2);

    ultimo().onclose?.({ code: 1006 });
    jest.advanceTimersByTime(1000);
    expect(SocketFalso.abiertos).toHaveLength(2);
    jest.advanceTimersByTime(1000);
    expect(SocketFalso.abiertos).toHaveLength(3);
  });

  it('no insiste si la sesión no es válida o si se cerró a propósito', () => {
    escucharReportes('abc', () => {});
    ultimo().onclose?.({ code: 4401 });

    const cerrar = escucharReportes('abc', () => {});
    cerrar();
    jest.advanceTimersByTime(60_000);

    expect(ultimo().cerrado).toBe(true);
    expect(SocketFalso.abiertos).toHaveLength(2);
  });
});
