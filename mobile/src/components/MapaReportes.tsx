import { useEffect, useState } from 'react';
import { StyleSheet, View } from 'react-native';
import MapView, { Marker, type Region } from 'react-native-maps';

import type { Reporte } from '@/models/reporte';
import type { Zona } from '@/models/zona';
import { colores, coloresCategoria } from '@/theme';

export type PropsMapa = {
  zonaInicial: Zona;
  reportes: Reporte[];
  /** Se llama cuando el estudiante termina de mover o acercar el mapa. */
  alMover: (zona: Zona) => void;
};

/**
 * Mapa con un círculo de color por reporte (Google Maps en Android, Apple Maps en iPhone).
 * react-native-maps no funciona en el navegador: ahí se usa MapaReportes.web.tsx.
 */
export function MapaReportes({ zonaInicial, reportes, alMover }: PropsMapa) {
  return (
    <MapView
      style={StyleSheet.absoluteFill}
      initialRegion={aRegion(zonaInicial)}
      onRegionChangeComplete={(region) => alMover(aZona(region))}
      toolbarEnabled={false}
    >
      {reportes.map((reporte) => (
        <Marcador key={reporte.id} reporte={reporte} />
      ))}
    </MapView>
  );
}

function Marcador({ reporte }: { reporte: Reporte }) {
  // Android convierte el marcador en una imagen. Se deja que lo redibuje un momento, hasta que
  // el círculo esté listo, y luego se apaga para que el mapa vaya fluido.
  const [dibujando, setDibujando] = useState(true);
  useEffect(() => {
    const reloj = setTimeout(() => setDibujando(false), 500);
    return () => clearTimeout(reloj);
  }, []);

  return (
    <Marker
      coordinate={{ latitude: reporte.latitud, longitude: reporte.longitud }}
      title={reporte.categoria_nombre}
      description={reporte.descripcion ?? undefined}
      anchor={{ x: 0.5, y: 0.5 }}
      tracksViewChanges={dibujando}
    >
      <View style={[styles.punto, { backgroundColor: coloresCategoria[reporte.categoria] }]} />
    </Marker>
  );
}

function aRegion(zona: Zona): Region {
  return {
    latitude: zona.latitud,
    longitude: zona.longitud,
    latitudeDelta: zona.deltaLatitud,
    longitudeDelta: zona.deltaLongitud,
  };
}

function aZona(region: Region): Zona {
  return {
    latitud: region.latitude,
    longitud: region.longitude,
    deltaLatitud: region.latitudeDelta,
    deltaLongitud: region.longitudeDelta,
  };
}

const styles = StyleSheet.create({
  punto: {
    width: 24,
    height: 24,
    borderRadius: 12,
    borderWidth: 3,
    borderColor: colores.blanco,
  },
});
