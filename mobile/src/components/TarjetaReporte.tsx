import Ionicons from '@expo/vector-icons/Ionicons';
import { Pressable, StyleSheet, Text, View } from 'react-native';

import type { Reporte } from '@/models/reporte';
import { haceCuanto, textoDistancia } from '@/models/textos';
import { colores, coloresCategoria, fuentes, medidas } from '@/theme';

type Props = {
  reporte: Reporte;
  /** Metros desde el estudiante. null si todavía no compartió su ubicación. */
  distancia: number | null;
  onCerrar: () => void;
};

/** Detalle del reporte que se tocó en el mapa. No muestra quién lo creó. */
export function TarjetaReporte({ reporte, distancia, onCerrar }: Props) {
  const datos = [haceCuanto(reporte.creado_en)];
  if (distancia !== null) datos.push(textoDistancia(distancia));
  if (reporte.es_mio) datos.push('lo reportaste tú');

  return (
    <View style={[styles.tarjeta, { borderLeftColor: coloresCategoria[reporte.categoria] }]}>
      <View style={styles.fila}>
        <Text style={styles.categoria}>{reporte.categoria_nombre}</Text>
        <Pressable onPress={onCerrar} hitSlop={12} accessibilityLabel="Cerrar detalle">
          <Ionicons name="close" size={22} color={colores.textoSecundario} />
        </Pressable>
      </View>
      <Text style={styles.descripcion}>{reporte.descripcion ?? 'Sin descripción'}</Text>
      <Text style={styles.datos}>{datos.join(' · ')}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  tarjeta: {
    padding: 16,
    gap: 6,
    borderRadius: medidas.radio,
    borderLeftWidth: 6,
    backgroundColor: colores.blanco,
    elevation: 6,
    shadowColor: colores.texto,
    shadowOpacity: 0.2,
    shadowRadius: 12,
    shadowOffset: { width: 0, height: 4 },
  },
  fila: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  categoria: { fontFamily: fuentes.negrita, fontSize: 16, color: colores.texto },
  descripcion: {
    fontFamily: fuentes.regular,
    fontSize: 14,
    lineHeight: 20,
    color: colores.texto,
  },
  datos: { fontFamily: fuentes.regular, fontSize: 12, color: colores.textoSecundario },
});
