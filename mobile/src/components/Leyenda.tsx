import Ionicons from '@expo/vector-icons/Ionicons';
import { useState } from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';

import { CATEGORIAS } from '@/models/reporte';
import { colores, fuentes, medidas } from '@/theme';

/** Qué significa cada color. Empieza cerrada para no tapar el mapa. */
export function Leyenda() {
  const [abierta, setAbierta] = useState(false);

  return (
    <Pressable
      style={styles.caja}
      onPress={() => setAbierta(!abierta)}
      accessibilityRole="button"
      accessibilityState={{ expanded: abierta }}
      accessibilityLabel="Leyenda de colores"
    >
      {abierta ? (
        CATEGORIAS.map((categoria) => (
          <View key={categoria.id} style={styles.fila}>
            <View style={[styles.punto, { backgroundColor: categoria.color }]} />
            <Text style={styles.texto}>{categoria.nombre}</Text>
          </View>
        ))
      ) : (
        <View style={styles.fila}>
          {CATEGORIAS.map((categoria) => (
            <View
              key={categoria.id}
              style={[styles.punto, { backgroundColor: categoria.color }]}
            />
          ))}
          <Ionicons name="chevron-up" size={16} color={colores.textoSecundario} />
        </View>
      )}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  caja: {
    paddingVertical: 12,
    paddingHorizontal: 14,
    gap: 8,
    borderRadius: medidas.radio,
    backgroundColor: colores.blanco,
    elevation: 4,
    shadowColor: colores.texto,
    shadowOpacity: 0.15,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 2 },
  },
  fila: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  punto: { width: 14, height: 14, borderRadius: 7 },
  texto: { fontFamily: fuentes.media, fontSize: 12, color: colores.texto },
});
