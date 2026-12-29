import Constants from 'expo-constants';
import { Platform } from 'react-native';

const PUERTO_API = 8000;

/**
 * Dirección del backend.
 *
 * - Si existe EXPO_PUBLIC_API_URL (archivo mobile/.env), manda esa.
 * - Si no, usa la compu desde la que Expo sirve la app: el celular ya conoce su IP,
 *   así nadie tiene que escribirla a mano cada vez que cambia el Wi-Fi.
 */
export function elegirUrl(fija: string | undefined, servidorExpo: string | undefined): string {
  if (fija?.trim()) return fija.trim().replace(/\/+$/, '');
  const equipo = servidorExpo?.split(':')[0] || 'localhost';
  return `http://${equipo}:${PUERTO_API}`;
}

function servidorExpo(): string | undefined {
  if (Platform.OS === 'web') {
    return typeof window === 'undefined' ? undefined : window.location.hostname;
  }
  return Constants.expoConfig?.hostUri;
}

export const URL_API = elegirUrl(process.env.EXPO_PUBLIC_API_URL, servidorExpo());
