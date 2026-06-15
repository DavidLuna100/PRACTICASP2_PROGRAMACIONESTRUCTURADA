from paquete1 import modulos, modulo_paquete

modulos.borrarPantalla()

nom="David"
ape="Luna"

nombre, apellidos=modulos.funcion4(nom, ape)

modulo_paquete.solicitarEdad()

edad=modulo_paquete.solicitarEdad()

print(f"Nombre: {nombre}\nApellidos: {apellidos}\nEdad: {edad}")