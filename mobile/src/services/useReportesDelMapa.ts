import { useFocusEffect } from 'expo-router';
import { useCallback, useRef, useState } from 'react';

import type { Reporte } from '@/models/reporte';
import { type Zona, ZONA_UCE } from '@/models/zona';

import { mensajeDe } from './api';
import { buscarCercanos } from './reportes';

/** Reportes de la zona visible. Se piden al abrir la pestaña y cada vez que se mueve el mapa. */
export function useReportesDelMapa() {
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

  return { reportes, error, cargando, recargar, mover };
}
