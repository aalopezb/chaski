import { useEffect, useRef, useState } from 'react';
import { StyleSheet, View } from 'react-native';
import MapView, { Marker, type Region } from 'react-native-maps';

import type { Reporte } from '@/models/reporte';
import type { Punto, Zona } from '@/models/zona';
import { colores, coloresCategoria } from '@/theme';

export type PropsMapa = {
  zonaInicial: Zona;
  reportes: Reporte[];
  /** Se llama cuando el estudiante termina de mover o acercar el mapa. */
  alMover: (zona: Zona) => void;
  /** Dónde está el estudiante. Al cambiar, el mapa se mueve hasta ahí y muestra el punto azul. */
  miUbicacion: Punto | null;
  alElegir: (reporte: Reporte) => void;
};

const DELTA_CERCA = 0.008; // unos 900 metros

/**
 * Mapa con un círculo de color por reporte (Google Maps en Android, Apple Maps en iPhone).
 * react-native-maps no funciona en el navegador: ahí se usa MapaReportes.web.tsx.
 */
export function MapaReportes({ zonaInicial, reportes, alMover, miUbicacion, alElegir }: PropsMapa) {
  const mapa = useRef<MapView>(null);

  useEffect(() => {
    if (!miUbicacion) return;
    mapa.current?.animateToRegion(
      aRegion({ ...miUbicacion, deltaLatitud: DELTA_CERCA, deltaLongitud: DELTA_CERCA }),
    );
  }, [miUbicacion]);

  return (
    <MapView
      ref={mapa}
      style={StyleSheet.absoluteFill}
      initialRegion={aRegion(zonaInicial)}
      onRegionChangeComplete={(region) => alMover(aZona(region))}
      toolbarEnabled={false}
      showsUserLocation={miUbicacion !== null}
      showsMyLocationButton={false}
    >
      {reportes.map((reporte) => (
        <Marcador key={reporte.id} reporte={reporte} alElegir={alElegir} />
      ))}
    </MapView>
  );
}

type PropsMarcador = { reporte: Reporte; alElegir: (reporte: Reporte) => void };

function Marcador({ reporte, alElegir }: PropsMarcador) {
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
      onPress={() => alElegir(reporte)}
      accessibilityLabel={reporte.categoria_nombre}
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
