import Ionicons from '@expo/vector-icons/Ionicons';
import { Pressable, StyleSheet, Text, View } from 'react-native';

import { Aviso } from '@/components/Aviso';
import { MapaReportes } from '@/components/MapaReportes';
import { ZONA_UCE } from '@/models/zona';
import { useReportesDelMapa } from '@/services/useReportesDelMapa';
import { colores, fuentes } from '@/theme';

/** Mapa colaborativo con los reportes de la zona que se ve en la pantalla. */
export default function Inicio() {
  const { reportes, error, cargando, recargar, mover } = useReportesDelMapa();

  const resumen = cargando
    ? 'Buscando reportes...'
    : reportes.length === 1
      ? '1 reporte en esta zona'
      : `${reportes.length} reportes en esta zona`;

  return (
    <View style={styles.pantalla}>
      <MapaReportes zonaInicial={ZONA_UCE} reportes={reportes} alMover={mover} />

      <View style={styles.arriba} pointerEvents="box-none">
        <Pressable style={styles.resumen} onPress={recargar} accessibilityLabel="Actualizar">
          <Text style={styles.resumenTexto}>{resumen}</Text>
          <Ionicons name="refresh" size={16} color={colores.azul} />
        </Pressable>
        <Aviso tipo="error" mensaje={error} />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  pantalla: { flex: 1, backgroundColor: colores.fondo },
  arriba: { position: 'absolute', top: 12, left: 16, right: 16, alignItems: 'center', gap: 8 },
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
