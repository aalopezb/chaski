"""Adaptador de desarrollo: en lugar de enviar un correo, imprime el código en la consola.

Cuando tengamos un servicio de correo (por ejemplo SMTP de Gmail o Resend), se crea otro
adaptador con el mismo método `enviar` y se cambia en api/dependencias.py.
"""

import logging

logger = logging.getLogger("chaski.verificacion")


class NotificadorConsola:
    def enviar(self, correo: str, nombre: str, codigo: str) -> None:
        mensaje = f"[Chaski] Código de verificación para {nombre} <{correo}>: {codigo}"
        print(mensaje, flush=True)
        logger.info(mensaje)
