from typing import List, Union
from .contacto import Contacto

class Correo:
    def __init__(self, asunto: str, mensaje: str, remitente: str, destinatarios: Union[Contacto, List[Contacto]], leido: bool = False):
        self.asunto: str = asunto
        self.mensaje: str = mensaje
        self.remitente: str = remitente
        
        # Permitimos uno o varios destinatarios
        if isinstance(destinatarios, list):
            self.destinatarios = destinatarios
        else:
            self.destinatarios = [destinatarios]
        
        self.leido: bool = leido

    def marcar_como_leido(self) -> None:
        self.leido = True

    def __str__(self):
        destinatarios = ", ".join([c.direccion_correo for c in self.destinatarios])
        estado = "Leído" if self.leido else "No leído"
        return (
            f"Asunto: {self.asunto}\n"
            f"De: {self.remitente}\n"
            f"Para: {destinatarios}\n"
            f"Mensaje: {self.mensaje}\n"
            f"Estado: {estado}\n"
        )