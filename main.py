import sys

# --- Módulo: Problema 1 (N-Reinas) ---
def es_seguro(tablero, fila, col, n):
    for i in range(fila):
        if tablero[i][col] == 'Q': return False
    for i, j in zip(range(fila - 1, -1, -1), range(col - 1, -1, -1)):
        if tablero[i][j] == 'Q': return False
    for i, j in zip(range(fila - 1, -1, -1), range(col + 1, n)):
        if tablero[i][j] == 'Q': return False
    return True

def resolver_n_reinas(tablero, fila, n, soluciones):
    if fila == n:
        soluciones.append(["".join(r) for r in tablero])
        return
    for col in range(n):
        if es_seguro(tablero, fila, col, n):
            tablero[fila][col] = 'Q'
            resolver_n_reinas(tablero, fila + 1, n, soluciones)
            tablero[fila][col] = '.'

# --- Módulo: Problema 2 (Subconjuntos) ---
def buscar_subconjuntos(lista, objetivo, indice, actual, soluciones):
    if sum(actual) == objetivo:
        soluciones.append(list(actual))
        return
    if sum(actual) > objetivo or indice == len(lista):
        return
    
    # Incluir elemento
    actual.append(lista[indice])
    buscar_subconjuntos(lista, objetivo, indice + 1, actual, soluciones)
    
    # Excluir elemento (Backtracking)
    actual.pop()
    buscar_subconjuntos(lista, objetivo, indice + 1, actual, soluciones)

# --- Módulo: Interfaz y Validación ---
def ejecutar():
    while True:
        print("\n--- AGENCIA DE SEGURIDAD DEL REINO ---")
        print("1. Vigilancia (N-Reinas) | 2. Recursos | 3. Salir")
        op = input("Seleccione: ")
        
        if op == '1':
            n = int(input("Tamaño (N): "))
            sol = []
            resolver_n_reinas([['.' for _ in range(n)] for _ in range(n)], 0, n, sol)
            print(f"Total: {len(sol)}")
            if sol: print("Ejemplo:\n" + "\n".join(sol[0]))
            
        elif op == '2':
            nums = list(map(int, input("Lista (ej: 2 3 5 7): ").split()))
            obj = int(input("Objetivo: "))
            sol = []
            buscar_subconjuntos(sorted(nums), obj, 0, [], sol)
            print(f"Soluciones: {sol}\nTotal: {len(sol)}")
            
        elif op == '3': break

if __name__ == "__main__":
    ejecutar()
