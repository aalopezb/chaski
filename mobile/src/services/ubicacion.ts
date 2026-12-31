import * as Location from 'expo-location';

import type { Punto } from '@/models/zona';

const MILISEGUNDOS_DE_ESPERA = 15_000;

export type MiUbicacion = Punto & { precisionMetros: number | null };

/** Error con un mensaje que le dice al estudiante qué hacer. */
export class ErrorDeUbicacion extends Error {}

/** Pide permiso (solo mientras se usa la app) y devuelve dónde está el celular. */
export async function obtenerUbicacion(): Promise<MiUbicacion> {
  const permiso = await Location.requestForegroundPermissionsAsync();
  if (!permiso.granted) {
    throw new ErrorDeUbicacion(
      permiso.canAskAgain
        ? 'Chaski necesita tu ubicación. Acepta el permiso para continuar.'
        : 'Activa el permiso de ubicación de Chaski en los ajustes del celular.',
    );
  }
  if (!(await Location.hasServicesEnabledAsync())) {
    throw new ErrorDeUbicacion('Enciende la ubicación (GPS) del celular.');
  }
  try {
    const { coords } = await conLimite(
      Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.High }),
    );
    return {
      latitud: coords.latitude,
      longitud: coords.longitude,
      precisionMetros: coords.accuracy,
    };
  } catch {
    throw new ErrorDeUbicacion('No encontramos tu ubicación. Sal a un lugar abierto y reintenta.');
  }
}

/** Dentro de un edificio el GPS puede no responder nunca: se espera un máximo de 15 segundos. */
function conLimite<T>(promesa: Promise<T>): Promise<T> {
  let reloj: ReturnType<typeof setTimeout>;
  const limite = new Promise<never>((_, rechazar) => {
    reloj = setTimeout(() => rechazar(new Error('tiempo agotado')), MILISEGUNDOS_DE_ESPERA);
  });
  return Promise.race([promesa, limite]).finally(() => clearTimeout(reloj));
}
