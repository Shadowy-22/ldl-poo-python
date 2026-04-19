from src.cuenta import Cuenta
from src.utils.mock_data import cargar_contactos, cargar_correos

## Entry Point de la App
def main():
    ## Cuenta única 
    cuenta1 = Cuenta(
        usuario="juanperez",
        direccion_correo="juan@example.com",
        servidor_entrada="imap.example.com",
        servidor_salida="smtp.example.com"
    )

    print(f"Agregando contactos en la cuenta {cuenta1.usuario}...")
    contactos = cargar_contactos()
    for c in contactos:
        cuenta1.agregar_contacto(c)

    cuenta1.mostrar_contactos()

    data = cargar_correos(contactos)

    # Recibimos todos los correos
    for correo in data["recibidos"]:
        cuenta1.agregar_correo_recibido(correo)

    # Enviamos todos los correos 
    for correo in data["enviados"]:
        cuenta1.enviar_correo(correo)

    # Marcar todos los correos como leídos
    print("\nCantidad de Correos No Leídos antes:", cuenta1.cantidad_no_leidos())
    print("Leyendo correos no leidos..")
    cuenta1.marcar_todos_leidos()
    print("Cantidad de Correos No Leídos despues:", cuenta1.cantidad_no_leidos())

    ## Mostrar bandeja de entrada y enviados
    print("\n======== RESUMEN FINAL ========")
    print("\nMostrando todos los correos:")
    cuenta1.mostrar_recibidos()
    cuenta1.mostrar_enviados()

    # Métricas
    print("Mostrando las Metricas: ")
    print("Total correos:", cuenta1.cantidad_correos())
    print("Recibidos:", cuenta1.cantidad_recibidos())
    print("Enviados:", cuenta1.cantidad_enviados())
    print("No leídos:", cuenta1.cantidad_no_leidos())
    print("Contactos:", cuenta1.cantidad_contactos())
    


## Aseguramos que main solo se ejecute cuando el script es ejecutado directamente 
## Si importamos este archivo desde otro lado, NO se ejecuta automáticamente 
if __name__ == "__main__":
        main()