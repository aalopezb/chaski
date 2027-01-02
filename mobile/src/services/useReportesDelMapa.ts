import { useFocusEffect } from 'expo-router';
import { useCallback, useEffect, useRef, useState } from 'react';
import { AppState } from 'react-native';

import { aplicarEvento } from '@/models/eventos';
import type { Reporte } from '@/models/reporte';
import { type Zona, ZONA_UCE } from '@/models/zona';

import { mensajeDe } from './api';
import { buscarCercanos } from './reportes';
import { useSesion } from './SesionContext';
import { escucharReportes } from './tiempoReal';

/**
 * Reportes de la zona visible. Se piden al abrir la pestaña y al mover el mapa,
 * y entre medio se actualizan en vivo por WebSocket.
 */
export function useReportesDelMapa() {
  const token = useSesion().sesion?.token;
  const [reportes, setReportes] = useState<Reporte[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [cargando, setCargando] = useState(false);
  const zona = useRef<Zona>(ZONA_UCE);
  const ultimoPedido = useRef(0);

  const recargar = useCallback(async () => {
    // Si el mapa se mueve dos veces seguidas, solo cuenta la respuesta del último pedido.
    const pedido = ++ultimoPedido.current;
    setCargando(true);
    try {
      const encontrados = await buscarCercanos(zona.current);
      if (pedido !== ultimoPedido.current) return;
      setReportes(encontrados);
      setError(null);
    } catch (e) {
      if (pedido === ultimoPedido.current) setError(mensajeDe(e));
    } finally {
      if (pedido === ultimoPedido.current) setCargando(false);
    }
  }, []);

  const mover = useCallback(
    (nueva: Zona) => {
      zona.current = nueva;
      recargar();
    },
    [recargar],
  );

  // Al volver a la pestaña se actualiza, por ejemplo después de crear un reporte.
  useFocusEffect(
    useCallback(() => {
      recargar();
    }, [recargar]),
  );

  useEffect(() => {
    if (!token) return;
    return escucharReportes(token, (evento) => {
      if (evento.tipo === 'conectado') {
        recargar(); // recupera lo que pasó mientras no había conexión
      } else {
        setReportes((lista) => aplicarEvento(lista, evento, zona.current));
      }
    });
  }, [token, recargar]);

  // El celular corta las conexiones en segundo plano: al volver a la app se actualiza.
  useEffect(() => {
    const suscripcion = AppState.addEventListener('change', (estado) => {
      if (estado === 'active') recargar();
    });
    return () => suscripcion.remove();
  }, [recargar]);

  return { reportes, error, cargando, recargar, mover };
}
