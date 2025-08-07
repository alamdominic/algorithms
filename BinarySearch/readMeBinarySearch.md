# Binary search 🧠 

## ¿Qué es un algoritmo?
Un conjunto de instrucciones para cumplir una tarea  

---

## 🔍 Binary Search (Búsqueda Binaria)

### ¿Para qué sirve?
Se usa para buscar un elemento en una lista ordenada de manera eficiente.

---
### ✅ Requisitos:
- La lista debe estar **ordenada**. Si no lo está, la búsqueda binaria **no funciona correctamente**.

### 💡 Ventajas:
- Mucho más eficiente que la búsqueda lineal (`O(n)`), especialmente en listas grandes.
- Complejidad computacional: `O(log₂ n)`

### ⚠️ Desventajas:
- No funciona en listas **desordenadas**.
- Si la lista cambia con frecuencia, **ordenar cada vez puede ser costoso**.

---

### Funcionamiento básico:
1. Tomar el valor del medio.
2. Comparar con el valor buscado:
   - Si es igual → ¡Encontrado!
   - Si es menor → Buscar en la mitad derecha.
   - Si es mayor → Buscar en la mitad izquierda.
3. Repetir el proceso hasta encontrar el valor o que no queden elementos.

---

## 📘 Ejemplo 

Supongamos una lista ordenada del 1 al 100.  
Buscas el número **89**:

1. Empiezas en la mitad: **50**.
2. Como **89 > 50**, buscas entre **51 y 100**.
3. Mitad de eso es **75**.
4. **89 > 75**, buscas entre **76 y 100**.
5. Repetir hasta encontrar **89**.

---

## ⏱️ ¿Cuántos pasos máximo necesita?

Se calcula con la fórmula:  
**Pasos máximos =** `log₂(N)`

**Ejemplo:**  
Buscar en una lista de 128 elementos →  
`log₂(128) = 7`  
➡️ Necesitas **máximo 7 pasos** para encontrar cualquier número en la lista.
