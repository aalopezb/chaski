import type { Estudiante } from '@/models/estudiante';

import { peticion } from './api';

export type DatosDeRegistro = {
  nombre: string;
  apellido: string;
  correo: string;
  codigo_dactilar: string;
  contrasena: string;
};

type RespuestaDeLogin = { access_token: string; estudiante: Estudiante };

const normalizarCorreo = (correo: string) => correo.trim().toLowerCase();

/** Crea la cuenta. El servidor envía un código de 6 dígitos al correo. */
export function registrar(datos: DatosDeRegistro): Promise<Estudiante> {
  return peticion('/auth/registro', {
    metodo: 'POST',
    cuerpo: { ...datos, correo: normalizarCorreo(datos.correo) },
  });
}

export function verificar(correo: string, codigo: string): Promise<Estudiante> {
  return peticion('/auth/verificar', {
    metodo: 'POST',
    cuerpo: { correo: normalizarCorreo(correo), codigo },
  });
}

export function reenviarCodigo(correo: string): Promise<{ mensaje: string }> {
  return peticion('/auth/reenviar-codigo', {
    metodo: 'POST',
    cuerpo: { correo: normalizarCorreo(correo) },
  });
}

export function iniciarSesion(correo: string, contrasena: string): Promise<RespuestaDeLogin> {
  return peticion('/auth/login', {
    metodo: 'POST',
    cuerpo: { correo: normalizarCorreo(correo), contrasena },
  });
}
