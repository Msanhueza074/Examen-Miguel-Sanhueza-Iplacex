def validar_usuario(nombre, clave):
    usuarios = {
        "juan": {"password": "admin", "tipo": "Administrador"},
        "pepe": {"password": "user", "tipo": "Usuario"}
    }

    nombre = nombre.lower()  # para evitar problemas con mayúsculas

    if nombre in usuarios and usuarios[nombre]["password"] == clave:
        tipo = usuarios[nombre]["tipo"]
        return f"Bienvenido {tipo} {nombre}"
    else:
        return "Usuario o contraseña incorrectos"
