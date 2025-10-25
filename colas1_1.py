class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class Cola:
    def __init__(self):
        self.frente = None  
        self.final = None    

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, dato):
        nuevo = Nodo(dato)
        if self.esta_vacia():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def desencolar(self):
        if self.esta_vacia():
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:  # Si la cola queda vacía
            self.final = None
        return dato

    def ver_primero(self):
        if self.esta_vacia():
            return None
        return self.frente.dato

# Ejemplo de uso
cola = Cola()

cola.encolar(10)
cola.encolar(20)
cola.encolar(30)

print("Primer elemento:", cola.ver_primero())   # Debe mostrar 10

print("Desencolando:", cola.desencolar())       # Debe mostrar 10
print("Desencolando:", cola.desencolar())       # Debe mostrar 20

print("Primer elemento ahora:", cola.ver_primero())  # Debe mostrar 30

print("Desencolando:", cola.desencolar())       # Debe mostrar 30
print("¿La cola está vacía?", cola.esta_vacia()) # Debe mostrar True
