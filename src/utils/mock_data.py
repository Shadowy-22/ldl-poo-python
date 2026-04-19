from src.contacto import Contacto
from src.correo import Correo


def cargar_contactos():
    contacto1 = Contacto("Ana", "Gomez", "ana@example.com")
    contacto2 = Contacto("Carlos", "Lopez", "carlos@example.com")
    return [contacto1, contacto2]


def cargar_correos(contactos):
    correo1 = Correo(
        asunto="Hola",
        mensaje="¿Cómo estás?",
        remitente="amigo@example.com",
        destinatarios=Contacto("Juan", "Perez", "juan@example.com")
    )

    correo2 = Correo(
        asunto="Reunión",
        mensaje="Nos vemos mañana",
        remitente="juan@example.com",
        destinatarios=contactos
    )

    return {
        "recibidos": [correo1],
        "enviados": [correo2]
    }