# Prácticas de Python

Mi bitácora de aprendizaje de Python desde cero: ejercicios de lógica de programación, organizados por nivel, con los errores que he cometido y lo que aprendí de cada uno.

Estudio el TSU en Inteligencia Artificial (Ingeniería en Tecnologías de la Información e Innovación Digital). La meta es tener una base sólida de programación antes de pasar a Python para IA (NumPy, Pandas, scikit-learn, PyTorch).

---

## Progreso

| Nivel | Tema | Ejercicios | Estado |
|---|---|---|---|
| 0 | Seguir código en papel (sin computadora) | — | ✅ Terminado |
| 1 | Operaciones básicas e `input()` | 4 | ✅ Terminado |
| 2 | Problemas de varios pasos | 3 | ✅ Terminado |
| 3 | Condicionales (`if` / `elif` / `else`) | 6 | ✅ Terminado |
| 4 | Bucle `while` | 6 | ✅ Terminado |
| 5 | Bucle `for` y `range()` | 6 | ✅ Terminado |
| 6 | Ejercicios combinados y `match` / `case` | 6 (+2 versiones mejoradas) | ✅ Terminado |
| 7 | Funciones | 19 (+1 versión mejorada) | 🔄 En curso |
| — | Listas | — | ⏳ Siguiente |
| — | Programación orientada a objetos (POO) | — | ⏳ Pendiente |

Empecé el 2 de diciembre de 2026. Guía de apoyo: *Curso intensivo de Python* (Eric Matthes, 3.ª edición).

---

## Ejercicios por nivel

### Nivel 1: Operaciones (`Nivel1_Operaciones`)
| Archivo | Ejercicio |
|---|---|
| `ej1_1.py` | El doble de un número |
| `ej1_2.py` | Precio con 16 % de IVA |
| `ej1_3.py` | Celsius a Fahrenheit |
| `ej1_4.py` | Área y perímetro de un rectángulo |

### Nivel 2: Varios pasos (`Nivel2_Calculos`)
| Archivo | Ejercicio |
|---|---|
| `ej2_1.py` | Edad en meses y días |
| `ej2_2.py` | Total de tacos y cambio (con validación de si alcanza el dinero) |
| `ej2_3.py` | Tiempo de viaje según distancia y velocidad |

### Nivel 3: Condicionales (`Nivel3_Condicionales`)
| Archivo | Ejercicio |
|---|---|
| `ej3_1.py` | Positivo, negativo o cero |
| `ej3_2.py` | Par o impar con `%` |
| `ej3_3.py` | Mayor o menor de edad |
| `ej3_4.py` | Calificación (Excelente / Aprobado / Reprobado / Inválida) con `if` anidado |
| `ej3_5.py` | El mayor de dos números o si son iguales |
| `ej3_6.py` | Tiempo de viaje validando velocidad y distancia |

### Nivel 4: `while` (`Nivel4_While`)
| Archivo | Ejercicio |
|---|---|
| `ej4_1.py` | Números del 1 al 10 |
| `ej4_2.py` | Cuenta regresiva y "¡Despegue!" |
| `ej4_3.py` | Suma de 1 hasta n (contador y acumulador) |
| `ej4_4.py` | Pedir números hasta escribir 0, contarlos y sumarlos |
| `ej4_5.py` | Pedir contraseña hasta acertar |
| `ej4_6.py` | Contraseña con máximo 3 intentos |

### Nivel 5: `for` y `range()` (`Nivel5_For`)
| Archivo | Ejercicio |
|---|---|
| `ej5_1.py` | Números del 1 al 10 |
| `ej5_2.py` | Pares del 2 al 20 |
| `ej5_3.py` | Tabla de multiplicar |
| `ej5_4.py` | Suma de 1 hasta n |
| `ej5_5.py` | Contar vocales (con `.lower()`) |
| `ej5_6.py` | FizzBuzz |

### Nivel 6: Combinados (`Nivel6_Combinados`)
| Archivo | Ejercicio |
|---|---|
| `ej6_1.py` | Contar pares e impares del 1 al n |
| `ej6_2.py` | 5 calificaciones: promedio, mayor y menor sin `max()` ni `min()` |
| `ej6_3.py` | ¿Es primo? |
| `ej6_4.py` / `ej6_4_v2.py` | Adivina el número (la v2 sin código repetido) |
| `ej6_5.py` / `ej6_5_v2.py` | Triángulo de asteriscos (la v2 invertido) |
| `ej6_6.py` | Calculadora con menú usando `while` y `match` / `case` |

### Nivel 7: Funciones (`Nivel7_Funciones`)
| Archivo | Ejercicio | Qué practica |
|---|---|---|
| `ej7_1.py` | Saludo | Definir y llamar una función |
| `ej7_2.py` / `ej7_2_v2.py` | Área del rectángulo | `return` y usar el resultado afuera |
| `ej7_3.py` | `es_par` | Función que devuelve `True` / `False` |
| `ej7_4.py` | Mayor de tres | Lógica con todos los casos (incluidos empates) |
| `ej7_5.py` | Convertidor de temperatura | Parámetro con valor por defecto |
| `ej7_6.py` | Total de compra con descuento | Tres parámetros, porcentajes |
| `ej7_7.py` | Categoría de IMC | Devolver texto, rangos sin huecos |
| `ej7_8.py` | Pago con horas extra | Valor por defecto como multiplicador |
| `ej7_9.py` | Calificación con letra | Validar primero y luego clasificar |
| `ej7_10.py` | Contar dígitos sin texto | `while` con `//` |
| `ej7_11.py` | Año bisiesto | Orden de condiciones (de lo específico a lo general) |
| `ej7_12.py` | ¿Aprobado? | Función + `input()` |
| `ej7_13.py` | Taquilla de cine | Función dentro de un `for` con acumulador |
| `ej7_14.py` | Calculadora con funciones | Programa principal organizado en funciones |
| `ej7_15.py` | Boleta de calificaciones | Dos funciones trabajando juntas |
| `ej7_16.py` | Conversión de tiempo | Una función que usa otras dos |
| `ej7_17.py` | Ticket de tienda | Funciones en cadena + bucle + acumulador |
| `ej7_18.py` | Clima de la semana | Varios contadores con lo que devuelve una función |
| `ej7_19.py` | Contraseña segura | `len()`, `.isdigit()`, `for ... else` |

---

## Errores que he cometido (y cómo los resolví)

### Sintaxis
- **`=` en lugar de `==`** dentro de un `if`. `=` guarda un valor; `==` compara.
- **`AND` en mayúsculas.** Las palabras de Python distinguen mayúsculas: es `and`.
- **`else` antes de `elif`.** El orden siempre es `if` → `elif` → `else`.
- **Un `if` sin bloque debajo** → `Expected indented block`. Toda línea que termina en `:` necesita al menos una línea con sangría.
- **Un operador faltante**: `monto(monto * porcentaje)` → Python lo interpretó como llamar a una función (`'int' object is not callable`).
- **Formato incompleto**: `:.f` en lugar de `:.2f`.

### Lógica
- **Huecos en los rangos con decimales.** Usaba `7 a 8.9`, y un 8.95 no entraba en ningún caso. Solución: `>= 7 and < 9`.
- **`>` contra `>=` en los límites.** Pagar exacto, tener 18 años o 12 años son casos límite que hay que probar siempre.
- **El orden de las condiciones.** En FizzBuzz y en el año bisiesto, la condición más específica va primero; si no, nunca se alcanza.
- **`//` en lugar de `%`** para saber si un número es múltiplo, y no comparar con `0` (`if i % 3:` es verdadero justo cuando **no** es múltiplo).
- **Decidir dentro del bucle antes de revisar todo.** En el primo y en la contraseña segura ponía `else: return False` dentro del `for`, y la función terminaba en la primera vuelta. Para decir "no hay ninguno" hay que revisar todos primero: **el bucle busca y lo que va después del bucle decide.**
- **Validar el dato equivocado.** En la división rechazaba el numerador 0, cuando el que no puede ser 0 es el denominador.
- **Porcentajes sin dividir entre 100.**
- **Reglas incompletas.** En "mayor de tres", el caso de dos números iguales devolvía `None`.

### Bucles
- **Bucles infinitos** por no actualizar la variable de la condición (contraseña con 3 intentos, calculadora con menú).
- **Condición que no expresaba lo que pedía el ejercicio**: `while num > 0` se detenía con negativos, cuando debía ser `while num != 0`.
- **`range()`**: olvidar que empieza en 0 y que el fin no se incluye. Regla: *fin = último número que quiero + 1*.
- **Sumarle 1 a la variable del `for`**: no sirve, porque el `for` la reemplaza en cada vuelta.
- **`print` dentro o fuera del bucle por la sangría**: el resultado salía repetido o una sola vez.
- **Usar `exit()`** para cortar un bucle en lugar de que la condición terminara sola.

### Funciones
- **`None` en la salida** por poner `print()` alrededor de una función que ya imprime, o por funciones sin `return`.
- **Llamar una función sin paréntesis** (`menu` en lugar de `menu()`, `resultado(promedio)` en lugar de pasarle el valor).
- **Llamar a la función principal desde sí misma** (`menu()` dentro de `menu()`) para repetir el menú: abre otra copia y al salir regresa con la opción vieja. Se resuelve con el bucle y una función pequeña `mostrar_menu()`.
- **Modificar una variable de afuera dentro de una función** (alcance de variables).
- **Repetir en el programa principal una regla que ya vive en una función** (comparar con 6 otra vez en lugar de usar lo que devuelve `resultado`).
- **`for` sobre un número** (`for i in len(texto)`) → `'int' object is not iterable`.
- **`password.len()` / `password.leng`**: el largo es `len(password)`.

### Tipos de datos y entrada
- **`int(input())` para datos con decimales** (calificaciones, horas): el programa truena con `5.9`. Uso `float`.
- **`ValueError`** al escribir algo que no es número (`10}`). Pendiente aprender `try` / `except`.

### Estilo
- Espacios dobles al usar comas en `print` → uso f-strings.
- `camelCase` → en Python es `snake_case`.
- Nombres con `ñ` o que tapan funciones de Python (`min`).
- Typos en los mensajes (`Ingesa`, `decuento`). Por lo menos demuestran que lo escribí yo. 😄

---

## Lo que aprendí (patrones que ya uso)

- **Método de 4 pasos**: entender el problema → resolverlo a mano → escribir los pasos en español → traducir a Python.
- **Probar los casos límite**: el 0, el 1, el valor exacto del límite, los negativos, acertar al primer intento.
- **Contador y acumulador**: se crean antes del bucle, se actualizan dentro y se usan después.
- **El bucle repite y después del bucle se decide** (4.6, 6.3, 6.4, 7.19).
- **De lo específico a lo general** en cadenas de condiciones con excepciones.
- **Validar primero, calcular después.**
- **Una función calcula y devuelve; el programa principal pide datos e imprime.**
- **Cada regla vive en un solo lugar**: si ya hay una función para algo, se usa en vez de repetir sus pasos.
- **Mejorar lo que ya funciona** (versiones `_v2`).

## Pendiente de reforzar
- Guardar en una variable el resultado de una función cuando se usa más de una vez.
- Ejercicios con `%` y `//` sobre dígitos (invertir un número).

---

## Siguiente
1. Terminar el nivel 7 (funciones) y el capítulo 8 del libro.
2. Listas (capítulos 3 y 4).
3. Programación orientada a objetos (capítulo 9).

## Cómo ejecutar un ejercicio

```bash
python Nivel7_Funciones/ej7_19.py
```
