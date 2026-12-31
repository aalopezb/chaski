/** Textos cortos para mostrar tiempos y distancias. */

export function haceCuanto(fechaIso: string, ahora: Date = new Date()): string {
  const minutos = Math.floor((ahora.getTime() - new Date(fechaIso).getTime()) / 60_000);
  if (minutos < 1) return 'ahora mismo';
  if (minutos < 60) return `hace ${minutos} min`;
  const horas = Math.floor(minutos / 60);
  if (horas < 24) return `hace ${horas} h`;
  const dias = Math.floor(horas / 24);
  return dias === 1 ? 'hace 1 día' : `hace ${dias} días`;
}

/** 87 -> "a 90 m", 1240 -> "a 1,2 km". Se redondea porque el GPS no es exacto. */
export function textoDistancia(metros: number): string {
  const decenas = Math.max(Math.round(metros / 10) * 10, 10);
  if (decenas < 1000) return `a ${decenas} m`;
  return `a ${(metros / 1000).toFixed(1).replace('.', ',')} km`;
}
