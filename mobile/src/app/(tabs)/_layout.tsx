import Ionicons from '@expo/vector-icons/Ionicons';
import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';
import { Redirect } from 'expo-router';
import { Tabs } from 'expo-router/js-tabs';

import { seccion } from '@/models/secciones';
import { useSesion } from '@/services/SesionContext';
import { colores, fuentes } from '@/theme';

// Tabs entrega el color como ColorValue; los íconos solo aceptan texto.
const comoTexto = (color: unknown) => (typeof color === 'string' ? color : undefined);

/** Barra de navegación inferior con las cuatro secciones. Sin sesión, vuelve al login. */
export default function TabsLayout() {
  const { cargando, sesion } = useSesion();
  if (cargando) return null;
  if (!sesion) return <Redirect href="/login" />;

  return (
    <Tabs
      screenOptions={{
        tabBarActiveTintColor: colores.azul,
        tabBarInactiveTintColor: colores.textoSecundario,
        tabBarLabelStyle: { fontFamily: fuentes.media, fontSize: 11 },
        tabBarStyle: { backgroundColor: colores.blanco, borderTopColor: colores.borde },
        headerStyle: { backgroundColor: colores.blanco },
        headerTitleStyle: { fontFamily: fuentes.negrita, fontSize: 18, color: colores.texto },
        headerShadowVisible: false,
      }}
    >
      <Tabs.Screen
        name="inicio"
        options={{
          title: seccion('inicio').titulo,
          tabBarIcon: ({ color, size, focused }) => (
            <Ionicons
              name={focused ? 'home' : 'home-outline'}
              size={size}
              color={comoTexto(color)}
            />
          ),
        }}
      />
      <Tabs.Screen
        name="reportes"
        options={{
          title: seccion('reportes').titulo,
          tabBarIcon: ({ color, size, focused }) => (
            <Ionicons
              name={focused ? 'warning' : 'warning-outline'}
              size={size}
              color={comoTexto(color)}
            />
          ),
        }}
      />
      <Tabs.Screen
        name="pertenencias"
        options={{
          title: seccion('pertenencias').titulo,
          tabBarIcon: ({ color, size, focused }) => (
            <MaterialCommunityIcons
              name={focused ? 'bag-personal' : 'bag-personal-outline'}
              size={size}
              color={comoTexto(color)}
            />
          ),
        }}
      />
      <Tabs.Screen
        name="perfil"
        options={{
          title: seccion('perfil').titulo,
          tabBarIcon: ({ color, size, focused }) => (
            <Ionicons
              name={focused ? 'person' : 'person-outline'}
              size={size}
              color={comoTexto(color)}
            />
          ),
        }}
      />
    </Tabs>
  );
}
