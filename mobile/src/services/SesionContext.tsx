import {
  createContext,
  type ReactNode,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
} from 'react';

import type { Estudiante } from '@/models/estudiante';

import { almacen } from './almacen';
import { cuandoExpire, usarToken } from './api';
import { iniciarSesion } from './identidad';

const CLAVE = 'chaski_sesion';

type Sesion = { token: string; estudiante: Estudiante };

type ValorDeSesion = {
  /** true mientras se lee la sesión guardada al abrir la app. */
  cargando: boolean;
  sesion: Sesion | null;
  entrar: (correo: string, contrasena: string) => Promise<void>;
  salir: () => void;
};

const SesionContext = createContext<ValorDeSesion | null>(null);

async function leerGuardada(): Promise<Sesion | null> {
  try {
    const texto = await almacen.leer(CLAVE);
    return texto ? (JSON.parse(texto) as Sesion) : null;
  } catch {
    return null; // si no se puede leer, se pide iniciar sesión otra vez
  }
}

/** Comparte la sesión con todas las pantallas y la guarda para la próxima vez. */
export function SesionProvider({ children }: { children: ReactNode }) {
  const [cargando, setCargando] = useState(true);
  const [sesion, setSesion] = useState<Sesion | null>(null);

  const salir = useCallback(() => {
    usarToken(null);
    setSesion(null);
    almacen.borrar(CLAVE).catch(() => {});
  }, []);

  useEffect(() => {
    cuandoExpire(salir); // si el servidor rechaza el token, se vuelve al login
    leerGuardada().then((guardada) => {
      if (guardada) {
        usarToken(guardada.token);
        setSesion(guardada);
      }
      setCargando(false);
    });
  }, [salir]);

  const entrar = useCallback(async (correo: string, contrasena: string) => {
    const respuesta = await iniciarSesion(correo, contrasena);
    const nueva = { token: respuesta.access_token, estudiante: respuesta.estudiante };
    usarToken(nueva.token);
    setSesion(nueva);
    // Si no se puede guardar, la sesión igual sirve hasta cerrar la app.
    await almacen.guardar(CLAVE, JSON.stringify(nueva)).catch(() => {});
  }, []);

  const valor = useMemo(
    () => ({ cargando, sesion, entrar, salir }),
    [cargando, sesion, entrar, salir],
  );
  return <SesionContext.Provider value={valor}>{children}</SesionContext.Provider>;
}

export function useSesion(): ValorDeSesion {
  const valor = useContext(SesionContext);
  if (!valor) throw new Error('useSesion solo funciona dentro de SesionProvider');
  return valor;
}
