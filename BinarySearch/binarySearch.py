# La función recibe una lista ordenada y un elemento (item) que se desea buscar.
def binary_search(list, item):
    #list.sort() paso opcional si no necesitas que la lista este exactamente original, sin embargo debes de tener en cuenta eso
    
    # Establecemos los límites iniciales de la búsqueda: 
    # 'low' apunta al primer índice y 'high' al último.
    low = 0 
    high = len(list) - 1 
    
    # Mientras la búsqueda sea válida (el rango no se haya agotado)
    while low <= high: 
        # Calculamos el índice medio entre 'low' y 'high'
        mid = (low + high) // 2
        
        # Obtenemos el valor en la posición media
        guess = list[mid]
        
        # Si encontramos el elemento, devolvemos su índice
        if guess == item:
            return mid
        
        # Si el elemento buscado es menor que el valor medio,
        # ajustamos el límite superior para buscar en la mitad izquierda
        if guess > item: 
            high = mid - 1
        else: 
            # Si el elemento buscado es mayor, buscamos en la mitad derecha
            low = mid + 1
    
    # Si salimos del bucle, significa que el elemento no está en la lista
    return None 


# Ejemplo de uso:
my_list = [1, 3, 5, 7, 9]

# Debería imprimir el índice 1, ya que 3 está en la posición 1
print(binary_search(my_list, 3))

# Debería imprimir None, ya que -1 no está en la lista
print(binary_search(my_list, -1))
