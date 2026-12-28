import { PantallaVacia } from '@/components/PantallaVacia';
import { seccion } from '@/models/secciones';

export default function Pertenencias() {
  const { titulo, mensaje } = seccion('pertenencias');
  return <PantallaVacia icono="briefcase" titulo={titulo} mensaje={mensaje} />;
}
