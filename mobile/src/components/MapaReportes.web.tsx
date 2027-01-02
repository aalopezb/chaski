import { useEffect } from 'react';
import { FlatList, Pressable, StyleSheet, Text, View } from 'react-native';

import { ZONA_UCE } from '@/models/zona';
import { colores, coloresCategoria, fuentes, medidas } from '@/theme';

import type { PropsMapa } from './MapaReportes';

/** En el navegador no hay mapa nativo: se muestra la misma información como lista. */
export function MapaReportes({ reportes, alMover, miUbicacion, alElegir }: PropsMapa) {
  useEffect(() => {
    if (miUbicacion) alMover({ ...ZONA_UCE, ...miUbicacion });
  }, [miUbicacion, alMover]);

  return (
    <FlatList
      style={StyleSheet.absoluteFill}
      contentContainerStyle={styles.lista}
      data={reportes}
      keyExtractor={(reporte) => reporte.id}
      ListHeaderComponent={
        <Text style={styles.nota}>El mapa se ve en el celular. Aquí está la lista de reportes.</Text>
      }
      renderItem={({ item }) => (
        <Pressable style={styles.fila} onPress={() => alElegir(item)}>
          <View style={[styles.punto, { backgroundColor: coloresCategoria[item.categoria] }]} />
          <View style={styles.textos}>
            <Text style={styles.categoria}>{item.categoria_nombre}</Text>
            <Text style={styles.descripcion}>{item.descripcion ?? 'Sin descripción'}</Text>
          </View>
        </Pressable>
      )}
    />
  );
}

const styles = StyleSheet.create({
  lista: { paddingTop: 72, paddingHorizontal: 16, paddingBottom: 96, gap: 8 },
  nota: { fontFamily: fuentes.regular, fontSize: 12, color: colores.textoSecundario },
  fila: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
    padding: 12,
    borderRadius: medidas.radio,
    backgroundColor: colores.blanco,
  },
  punto: { width: 16, height: 16, borderRadius: 8 },
  textos: { flex: 1 },
  categoria: { fontFamily: fuentes.seminegrita, fontSize: 13, color: colores.texto },
  descripcion: { fontFamily: fuentes.regular, fontSize: 12, color: colores.textoSecundario },
});
