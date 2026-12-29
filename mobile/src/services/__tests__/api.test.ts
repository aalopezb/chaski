import { beforeEach, describe, expect, it, jest } from '@jest/globals';

import { cuandoExpire, ErrorDeApi, mensajeDelServidor, peticion, usarToken } from '../api';

const fetchFalso = jest.fn<typeof fetch>();
const alExpirar = jest.fn();

function responder(estado: number, cuerpo?: unknown) {
  fetchFalso.mockResolvedValueOnce({
    ok: estado < 400,
    status: estado,
    text: async () => (cuerpo === undefined ? '' : JSON.stringify(cuerpo)),
  } as Response);
}

beforeEach(() => {
  fetchFalso.mockReset();
  alExpirar.mockReset();
  globalThis.fetch = fetchFalso as unknown as typeof fetch;
  usarToken(null);
  cuandoExpire(alExpirar);
});

describe('peticion', () => {
  it('envía el cuerpo como JSON y devuelve la respuesta', async () => {
    responder(201, { id: '1' });

    await expect(
      peticion('/reportes', { metodo: 'POST', cuerpo: { categoria: 'rojo' } }),
    ).resolves.toEqual({ id: '1' });

    const [url, opciones] = fetchFalso.mock.calls[0];
    expect(url).toMatch(/:8000\/reportes$/);
    expect(opciones?.body).toBe('{"categoria":"rojo"}');
  });

  it('agrega el token cuando hay sesión', async () => {
    usarToken('abc');
    responder(200, []);

    await peticion('/reportes/cercanos');

    expect(fetchFalso.mock.calls[0][1]?.headers).toEqual({ Authorization: 'Bearer abc' });
  });

  it('acepta respuestas vacías (204)', async () => {
    responder(204);

    await expect(peticion('/algo')).resolves.toBeNull();
  });

  it('muestra el mensaje del servidor', async () => {
    responder(409, { detail: 'Ya existe una cuenta' });

    await expect(peticion('/auth/registro')).rejects.toMatchObject({
      message: 'Ya existe una cuenta',
      estado: 409,
    });
  });

  it('sin conexión da un error con estado 0', async () => {
    fetchFalso.mockRejectedValueOnce(new TypeError('Network request failed'));

    const error = await peticion('/health').catch((e: unknown) => e);

    expect(error).toBeInstanceOf(ErrorDeApi);
    expect((error as ErrorDeApi).estado).toBe(0);
  });

  it('avisa que la sesión venció solo si había un token', async () => {
    responder(401, { detail: 'Correo o contraseña incorrectos' });
    await peticion('/auth/login').catch(() => {});
    expect(alExpirar).not.toHaveBeenCalled();

    usarToken('viejo');
    responder(401, { detail: 'La sesión expiró' });
    await peticion('/reportes/cercanos').catch(() => {});
    expect(alExpirar).toHaveBeenCalledTimes(1);
  });
});

describe('mensajeDelServidor', () => {
  it('entiende los tres formatos posibles', () => {
    expect(mensajeDelServidor({ detail: 'Hola' }, 400)).toBe('Hola');
    expect(mensajeDelServidor({ detail: [{ msg: 'x' }] }, 422)).toBe(
      'Revisa los datos ingresados.',
    );
    expect(mensajeDelServidor(null, 500)).toBe('El servidor respondió con un error (500).');
  });
});
