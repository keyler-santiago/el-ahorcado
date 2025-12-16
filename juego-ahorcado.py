# * Línea sin color

import platform
import random
import os

def obtener_palabra_secreta() -> str:
    palabras = ["casa", "perro", "gato", "arbol", "sol", "luna", "agua", "fuego", "tierra", "aire", "mesa", "silla", "puerta", "ventana", "techo", "pared", "piso", "camino", "calle", "ciudad", "pueblo", "campo", "montaña", "rio", "mar", "oceano", "playa", "arena", "roca", "piedra", "flor", "hoja", "raiz", "semilla", "fruto", "bosque", "selva", "desierto", "lluvia", "nieve", "viento", "tormenta", "nube", "cielo", "estrella", "planeta", "universo", "galaxia", "tiempo", "espacio", "dia", "noche", "mañana", "tarde", "semana", "mes", "año", "siglo", "historia", "memoria", "persona", "hombre", "mujer", "niño", "niña", "familia", "amigo", "vecino", "gente", "grupo", "trabajo", "oficio", "empleo", "empresa", "negocio", "dinero", "precio", "valor", "pago", "compra", "venta", "mercado", "tienda", "producto", "servicio", "cliente", "usuario", "sistema", "programa", "codigo", "computador", "teclado", "pantalla", "raton", "archivo", "carpeta", "red", "internet", "servidor", "datos", "informacion", "mensaje", "correo", "imagen", "video", "audio", "texto", "palabra", "letra", "frase", "libro", "revista", "periodico", "noticia", "articulo", "autor", "lector", "lectura", "escritura", "idioma", "lenguaje", "gramatica", "ortografia", "significado", "idea", "pensamiento", "mente", "cerebro", "razon", "logica", "numero", "cifra", "cantidad", "total", "suma", "resta", "multiplicacion", "division", "resultado", "promedio", "media", "mediana", "moda", "tabla", "grafica", "datos", "estadistica", "probabilidad", "analisis", "calculo", "ciencia", "fisica", "quimica", "biologia", "matematicas", "astronomia", "geografia", "historia", "educacion", "escuela", "colegio", "universidad", "clase", "leccion", "tarea", "examen", "nota", "aprendizaje", "estudio", "conocimiento", "salud", "medicina", "doctor", "enfermera", "hospital", "clinica", "paciente", "sintoma", "tratamiento", "cura", "cuerpo", "cabeza", "brazo", "mano", "pierna", "pie", "ojo", "oreja", "nariz", "boca", "corazon", "pulmon", "sangre", "hueso", "musculo", "piel", "energia", "fuerza", "movimiento", "accion", "deporte", "juego", "equipo", "jugador", "partido", "gol", "punto", "regla", "torneo", "competencia", "arte", "musica", "pintura", "escultura", "danza", "teatro", "cine", "pelicula", "actor", "director", "cancion", "ritmo", "melodia", "sonido", "instrumento", "guitarra", "piano", "bateria", "violin", "voz", "cultura", "tradicion", "costumbre", "fiesta", "celebracion", "evento", "reunion", "viaje", "turismo", "hotel", "avion", "carro", "bus", "tren", "bicicleta", "caminar", "correr", "saltar", "volar", "nadar", "comida", "bebida", "pan", "arroz", "pasta", "carne", "pollo", "pescado", "fruta", "verdura", "manzana", "banana", "naranja", "uva", "pera", "fresa", "tomate", "cebolla", "ajo", "papa", "azucar", "sal", "aceite", "agua", "leche", "cafe", "te", "jugo", "refresco", "postre", "dulce", "chocolate", "helado", "pastel", "galleta", "sopa", "ensalada", "desayuno", "almuerzo", "cena", "hogar", "cocina", "baño", "dormitorio", "sala", "comedor", "garaje", "jardin", "patio", "balcon", "ropa", "camisa", "pantalon", "zapato", "media", "chaqueta", "abrigo", "sombrero", "vestido", "falda", "color", "rojo", "azul", "verde", "amarillo", "negro", "blanco", "gris", "naranja", "morado", 'lua']
    # palabras = ['python', 'javascript', 'java', 'angular', 'django', 'tensorflow', 'react', 'typescript', 'git', 'flask']
    return random.choice(palabras)

def mostrar_progreso(palabra_secreta, letras_adivinadas):
    adivinado = ''

    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            adivinado += letra
        else:
            adivinado += "_"
    return adivinado

def juego_ahorcado():
    palabra_secreta = obtener_palabra_secreta()
    letras_adivinadas = []
    intentos = 7
    juego_terminado = False

    print ('¡Bienvenido al juego del ahorcado!')
    print (f'¡Tienes {intentos} intentos para adivinar la palabra secreta!')
    print ('Si quieres salir digita \'salir\'')
    print (mostrar_progreso(palabra_secreta, letras_adivinadas), 'la cantidad de letras de la palabra es: ', len(palabra_secreta))


    while not juego_terminado and intentos > 0:
        adivinanza = input('Introduce un letra: ').lower()

        if adivinanza == 'salir':
            siONo = input('Estas seguro de querer salir Presiona enter y si no quieres salir escribe no: ')
            if platform.system() == "Windows" and not siONo:
                os.system('cls') # Comando para Windows
                break
        elif len(adivinanza) != 1 or not adivinanza.isalpha():
            print('Porfavor introduzca una letra válida(Sólo escribir una letra)')
        elif adivinanza in letras_adivinadas:
            print ('Ya has utilizado esa letra prueba con otra')
        else:
            letras_adivinadas.append(adivinanza)

            if adivinanza in palabra_secreta:
                print(f'¡Muy bien has acertado, la letra {adivinanza} esta en la palabra secreta! 😎🎉')
                print (f'Tienes {intentos} intentos')
            else:
                intentos -= 1
                print(f'Lo siento mucho la letra {adivinanza} no esta en la palabra secreta 😭😭')
                print(f'Te quedan {intentos} intentos')

        progreso_actual = mostrar_progreso(palabra_secreta, letras_adivinadas)
        print(progreso_actual)

        if "_" not in progreso_actual:
            juego_terminado = True
            print(f'¡Felicitaciones has ganado! la palabra completa es: {palabra_secreta}')
    if intentos == 0:
        print(f'Lo siento mucho se te han acabado los intentos, la palabra secreta era {palabra_secreta}')

juego_ahorcado()