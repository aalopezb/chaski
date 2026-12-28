import { PantallaVacia } from '@/components/PantallaVacia';
import { seccion } from '@/models/secciones';

export default function Inicio() {
  const { titulo, mensaje } = seccion('inicio');
  return <PantallaVacia icono="home" titulo={titulo} mensaje={mensaje} />;
}
