import { URL_API } from './config';

const MILISEGUNDOS_DE_ESPERA = 15_000;

/** Error con un mensaje listo para mostrar. `estado` es el código HTTP, o 0 si no hubo conexión. */
export class ErrorDeApi extends Error {
  constructor(
    mensaje: string,
    readonly estado: number,
  ) {
    super(mensaje);
    this.name = 'ErrorDeApi';
  }
}

export function mensajeDe(error: unknown): string {
  return error instanceof ErrorDeApi ? error.message : 'Algo salió mal. Inténtalo de nuevo.';
}

let token: string | null = null;
let alExpirar: () => void = () => {};

/** SesionContext avisa aquí qué token usar y qué hacer si el servidor ya no lo acepta. */
export function usarToken(nuevo: string | null) {
  token = nuevo;
}

export function cuandoExpire(accion: () => void) {
  alExpirar = accion;
}

type Opciones = {
  metodo?: 'GET' | 'POST';
  /** Un objeto se envía como JSON; un FormData, tal cual (para subir archivos). */
  cuerpo?: object;
};

export async function peticion<T>(ruta: string, opciones: Opciones = {}): Promise<T> {
  const { metodo = 'GET', cuerpo } = opciones;
  const tokenUsado = token;
  const esFormulario = cuerpo instanceof FormData;
  const cabeceras: Record<string, string> = {};
  if (tokenUsado) cabeceras.Authorization = `Bearer ${tokenUsado}`;
  // Con FormData, fetch pone solo el Content-Type porque lleva un separador propio.
  if (cuerpo && !esFormulario) cabeceras['Content-Type'] = 'application/json';

  const cancelador = new AbortController();
  const reloj = setTimeout(() => cancelador.abort(), MILISEGUNDOS_DE_ESPERA);
  let respuesta: Response;
  let datos: unknown;
  try {
    respuesta = await fetch(`${URL_API}${ruta}`, {
      method: metodo,
      headers: cabeceras,
      body: esFormulario ? cuerpo : cuerpo && JSON.stringify(cuerpo),
      signal: cancelador.signal,
    });
    const texto = await respuesta.text();
    datos = texto ? leerJson(texto) : null;
  } catch {
    throw new ErrorDeApi('No se pudo conectar con el servidor. Revisa tu conexión.', 0);
  } finally {
    clearTimeout(reloj);
  }

  if (!respuesta.ok) {
    // Un 401 con token significa que la sesión venció. En el login no hay token todavía.
    if (respuesta.status === 401 && tokenUsado && tokenUsado === token) alExpirar();
    throw new ErrorDeApi(mensajeDelServidor(datos, respuesta.status), respuesta.status);
  }
  return datos as T;
}

function leerJson(texto: string): unknown {
  try {
    return JSON.parse(texto);
  } catch {
    return null;
  }
}

/** FastAPI devuelve {"detail": "texto"}, o una lista cuando falla la validación de Pydantic. */
export function mensajeDelServidor(datos: unknown, estado: number): string {
  const detalle = (datos as { detail?: unknown } | null)?.detail;
  if (typeof detalle === 'string') return detalle;
  if (Array.isArray(detalle)) return 'Revisa los datos ingresados.';
  return `El servidor respondió con un error (${estado}).`;
}
