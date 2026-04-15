from src.cuenta import Cuenta
from src.correo import Correo
from src.contacto import Contacto

## Entry Point de la App
def main():
    ## Crear una cuenta
    cuenta1 = Cuenta(
        usuario="juanperez",
        direccion_correo="juan@example.com",
        servidor_entrada="imap.example.com",
        servidor_salida="smtp.example.com"
    )

    ## Contactos
    contacto1 = Contacto("Ana", "Gomez", "ana@example.com")
    contacto2 = Contacto("Carlos", "Lopez", "carlos@example.com")

    ## Correos

    # Creamos un contacto
    destinatario1 = Contacto("Juan", "Perez", "juan@example.com")

    correo1 = Correo(
        asunto="Hola",
        mensaje="¿Cómo estás?",
        remitente="amigo@example.com",
        destinatarios=destinatario1
    )

    # TODO: Implementar Funcionalidad

    print("Hello World")


## Aseguramos que main solo se ejecute cuando el script es ejecutado directamente 
## Si importamos este archivo desde otro lado, NO se ejecuta automáticamente 
if __name__ == "__main__":
        main()