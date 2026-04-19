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
        return len(self.recibidos) + len(self.enviados)
    
    def cantidad_recibidos(self) -> int: 
        return len(self.recibidos)
    
    def cantidad_enviados(self) -> int: 
        return len(self.enviados)

    def cantidad_no_leidos(self) -> int: 
        return sum(1 for correo in self.recibidos if not correo.leido)

    def cantidad_contactos(self) -> int: 
        return len(self.contactos)

    ### ACCIONES ###    
    def agregar_correo_recibido(self, correo: Correo) -> None:
        self.recibidos.append(correo)
        print(f"[RECIBIDO] {correo.asunto} de {correo.remitente}")

    def enviar_correo(self, correo: Correo) -> None:
        correo.marcar_como_leido() 
        self.enviados.append(correo)
        destinatarios = ", ".join([c.direccion_correo for c in correo.destinatarios])
        print(f"[ENVIADO] {correo.asunto} para {destinatarios}")

    def agregar_contacto(self, contacto: Contacto) -> None:
        ## Agregamos contacto solo si no lo tenemos
        if contacto not in self.contactos:
            self.contactos.append(contacto)
            print(f"[CONTACTO AGREGADO] {contacto.nombre} {contacto.apellido}")

    def mostrar_contactos(self) -> None:
        print("\n--- Contactos ---")
        for c in self.contactos:
            print(f"{c.nombre} {c.apellido} - {c.direccion_correo}")        

    def marcar_todos_leidos(self) -> None:
        for correo in self.recibidos:
            correo.marcar_como_leido()

    ### Helpers ####
    def mostrar_recibidos(self) -> None:
        print(f"\n=== BANDEJA DE ENTRADA ({len(self.recibidos)}) ===")
        for correo in self.recibidos:
            print(correo)
            print("-" * 40)

    def mostrar_enviados(self) -> None:
        print(f"\n=== CORREOS ENVIADOS ({len(self.enviados)}) ===")
        for correo in self.enviados:
            print(correo)
            print("-" * 40)