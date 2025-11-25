SITE_NAME = "pagina-web-erasmo"
AUTHOR = "Erasmo Salazar"
ENV = "development"

def mensaje_bienvenida():
    return f"Bienvenido a {SITE_NAME}, un espacio donde la estadística se une con la poesía."

def glifo_paisaje():
    return """
    🌄 Quebrada Seca, ríos y montañas
    📘 Ciencia y poesía entrelazadas
    ✨ IA como aliada creativa
    """

if __name__ == "__main__":
    print(mensaje_bienvenida())
    print(glifo_paisaje())