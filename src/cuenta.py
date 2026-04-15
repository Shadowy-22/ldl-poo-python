from typing import List
from .correo import Correo
from .contacto import Contacto


class Cuenta:
    def __init__(self, usuario: str, direccion_correo: str, servidor_entrada: str, servidor_salida: str):
        self.usuario: str = usuario
        self.direccion_correo: str = direccion_correo
        self.servidor_entrada: str = servidor_entrada
        self.servidor_salida: str = servidor_salida
        
        # Bandeja de entrada simple
        self.recibidos: List[Correo] = []
        self.enviados: List[Correo] = []
        self.contactos: List[Contacto] = []

    ### METRICAS ###
    def cantidad_correos(self) -> int: 
        ...
    
    def cantidad_recibidos(self) -> int: 
        ...
    
    def cantidad_enviados(self) -> int: 
        ...

    def cantidad_no_leidos(self) -> int: 
        ...

    def cantidad_contactos(self) -> int: 
        ...


    ### ACCIONES ###    
    def agregar_correo_recibido(self) -> None:
        ...
    
    def enviar_correo(self) -> None: 
        ...
    
    def agregar_contacto(self, contacto: Contacto) -> None:
        self.contactos.append(contacto)