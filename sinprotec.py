import threading

contador = 0

def incrementar(n):
    global contador
    for _ in range(n):
        contador += 1  # acceso inseguro

hilos = []
for _ in range(5):
    t = threading.Thread(target=incrementar, args=(100000,))
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()

print("Esperado:", 5 * 100000)
print("Obtenido:", contador)