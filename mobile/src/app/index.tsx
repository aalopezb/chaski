import { Redirect } from 'expo-router';

import { useSesion } from '@/services/SesionContext';

/** Con una sesión guardada, la app abre en el inicio; si no, en el login. */
export default function Index() {
  const { cargando, sesion } = useSesion();
  if (cargando) return null;
  return <Redirect href={sesion ? '/inicio' : '/login'} />;
}
