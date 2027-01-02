import Ionicons from '@expo/vector-icons/Ionicons';
import { useState } from 'react';
import { ActivityIndicator, Pressable, StyleSheet, Text, View } from 'react-native';

import { Aviso } from '@/components/Aviso';
import { Leyenda } from '@/components/Leyenda';
import { MapaReportes } from '@/components/MapaReportes';
import { TarjetaReporte } from '@/components/TarjetaReporte';
import { distanciaMetros, ZONA_UCE } from '@/models/zona';
import { ErrorDeUbicacion, type MiUbicacion, obtenerUbicacion } from '@/services/ubicacion';
import { useReportesDelMapa } from '@/services/useReportesDelMapa';
import { colores, fuentes } from '@/theme';

/** Mapa colaborativo con los reportes de la zona que se ve en la pantalla. */
export default function Inicio() {
  const { reportes, error, cargando, recargar, mover } = useReportesDelMapa();
  const [miUbicacion, setMiUbicacion] = useState<MiUbicacion | null>(null);
  const [errorUbicacion, setErrorUbicacion] = useState<string | null>(null);
  const [ubicando, setUbicando] = useState(false);
  const [elegidoId, setElegidoId] = useState<string | null>(null);
  // Se busca en la lista actual: si retiran el reporte, la tarjeta se cierra sola.
  const elegido = reportes.find((reporte) => reporte.id === elegidoId);

  async function irAMiUbicacion() {
    if (ubicando) return;
    setUbicando(true);
    setErrorUbicacion(null);
    try {
      setMiUbicacion(await obtenerUbicacion());
    } catch (e) {
      setErrorUbicacion(e instanceof ErrorDeUbicacion ? e.message : 'No se pudo ubicarte.');
    } finally {
      setUbicando(false);
    }
  }

  const resumen = cargando
    ? 'Buscando reportes...'
    : reportes.length === 1
      ? '1 reporte en esta zona'
      : `${reportes.length} reportes en esta zona`;

  return (
    <View style={styles.pantalla}>
      <MapaReportes
        zonaInicial={ZONA_UCE}
        reportes={reportes}
        alMover={mover}
        miUbicacion={miUbicacion}
        alElegir={(reporte) => setElegidoId(reporte.id)}
      />

      <View style={styles.arriba} pointerEvents="box-none">
        <Pressable style={styles.resumen} onPress={recargar} accessibilityLabel="Actualizar">
          <Text style={styles.resumenTexto}>{resumen}</Text>
          <Ionicons name="refresh" size={16} color={colores.azul} />
        </Pressable>
        <Aviso tipo="error" mensaje={error ?? errorUbicacion} />
      </View>

      <View style={styles.abajo} pointerEvents="box-none">
        <View style={styles.controles} pointerEvents="box-none">
          <Leyenda />
          <Pressable
            style={styles.ubicar}
            onPress={irAMiUbicacion}
            accessibilityRole="button"
            accessibilityLabel="Ir a mi ubicación"
          >
            {ubicando ? (
              <ActivityIndicator color={colores.azul} />
            ) : (
              <Ionicons name="locate" size={24} color={colores.azul} />
            )}
          </Pressable>
        </View>
        {elegido ? (
          <TarjetaReporte
            reporte={elegido}
            distancia={miUbicacion && distanciaMetros(miUbicacion, elegido)}
            onCerrar={() => setElegidoId(null)}
          />
        ) : null}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, backgroundColor: colores.fondo },
  arriba: { position: 'absolute', top: 12, left: 16, right: 16, alignItems: 'center', gap: 8 },
  abajo: { position: 'absolute', bottom: 16, left: 16, right: 16, gap: 12 },
  controles: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-end' },
  ubicar: {
    width: 52,
    height: 52,
    borderRadius: 26,
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: colores.blanco,
    elevation: 4,
    shadowColor: colores.texto,
    shadowOpacity: 0.15,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 2 },
  },
  resumen: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
    paddingVertical: 10,
    paddingHorizontal: 16,
    borderRadius: 20,
    backgroundColor: colores.blanco,
    elevation: 4,
    shadowColor: colores.texto,
    shadowOpacity: 0.15,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 2 },
  },
  resumenTexto: { fontFamily: fuentes.seminegrita, fontSize: 13, color: colores.texto },
});
