import { coloresCategoria } from '@/theme';

export type CategoriaId = keyof typeof coloresCategoria;

/** Un reporte tal como lo devuelve GET /reportes/cercanos. No trae al autor: es anónimo. */
export type Reporte = {
  id: string;
  categoria: CategoriaId;
  categoria_nombre: string;
  descripcion: string | null;
  latitud: number;
  longitud: number;
  creado_en: string;
  es_mio?: boolean;
  distancia_metros?: number;
};

export type Categoria = { id: CategoriaId; nombre: string; ejemplos: string; color: string };

/** Las cuatro categorías del mapa, con los mismos nombres que usa el backend. */
export const CATEGORIAS: readonly Categoria[] = [
  {
    id: 'rojo',
    nombre: 'Incidentes / Inseguridad',
    ejemplos: 'Robos, asaltos, acoso o amenazas',
    color: coloresCategoria.rojo,
  },
  {
    id: 'amarillo',
    nombre: 'Precaución',
    ejemplos: 'Poca luz, tráfico o personas sospechosas',
    color: coloresCategoria.amarillo,
  },
  {
    id: 'verde',
    nombre: 'Lugares seguros',
    ejemplos: 'Garitas, policía o puntos de auxilio',
    color: coloresCategoria.verde,
  },
  {
    id: 'gris',
    nombre: 'Otros',
    ejemplos: 'Eventos o avisos de la comunidad',
    color: coloresCategoria.gris,
  },
];
