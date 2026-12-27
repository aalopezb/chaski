import Ionicons from '@expo/vector-icons/Ionicons';
import MaterialCommunityIcons from '@expo/vector-icons/MaterialCommunityIcons';
import { Tabs } from 'expo-router/js-tabs';

import { seccion } from '@/models/secciones';
import { colores, fuentes } from '@/theme';

// Tabs entrega el color como ColorValue; los íconos solo aceptan texto.
const comoTexto = (color: unknown) => (typeof color === 'string' ? color : undefined);

/** Barra de navegación inferior con las cuatro secciones del prototipo. */
export default function TabsLayout() {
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
