# Segundo experimento: cuándo compensa la criba

Comparamos dos búsquedas del **menor** no residuo cuadrático. Ambas usan el símbolo de Jacobi. Una prueba enteros consecutivos y la otra prueba primos de una lista construida con una criba. Para cada tamaño se construye una lista completa hasta un límite conservador que cubre la cota de Bach, 2 ln²(p). La búsqueda conserva una alternativa exhaustiva si se agota la lista.

## Resultados

| Bits | Módulos | Enteros (µs/búsqueda) | Primos con lista preparada (µs/búsqueda) | Criba (ms) | Equilibrio estimado (búsquedas) |
|---:|---|---:|---:|---:|---:|
| 64 | Impares generales | 2,065 | 1,440 | 0,175 | 291 |
| 64 | p ≡ 1 mod 120 | 7,638 | 3,670 | 0,175 | 45 |
| 256 | Impares generales | 3,420 | 2,255 | 2,741 | 2348 |
| 256 | p ≡ 1 mod 120 | 9,860 | 4,815 | 2,741 | 543 |
| 1024 | Impares generales | 5,443 | 4,270 | 46,299 | 40348 |
| 1024 | p ≡ 1 mod 120 | 21,593 | 10,828 | 46,299 | 4327 |

«Equilibrio» es la primera cantidad entera de búsquedas cuya estimación de ahorro supera el coste de preparar la lista. Se calcula con la mediana de la diferencia emparejada por lote dividida entre 20 y con la mediana del tiempo de criba. Es una extrapolación a partir de lotes de 20, con los mismos módulos reutilizados en cada ronda. Una búsqueda aislada que construye toda la criba pagaría ese coste por completo. El umbral podría cambiar con una criba incremental, una lista persistida o un backend compilado.

## Reproducción

- Ejecutar `python -m pip install sympy==1.13.1` y luego `python grh_jacobi_benchmark.py`.
- Entorno medido: Python 3.12.1, SymPy 1.13.1, backend Jacobi Python, Windows AMD64.
- Se generaron 120 módulos de cada grupo y tamaño con semilla fija, para un total de 720. Se excluyó del cronómetro la generación de módulos y se contrastaron las dos respuestas con el criterio de Euler. SymPy usa una prueba de probable primalidad para entradas grandes.
- Cada grupo se midió en 15 rondas de seis lotes emparejados, con orden alternado y los mismos 20 módulos para ambos métodos. Los números en µs son medianas por lote divididas entre 20. Los tiempos de criba se reutilizan en el CSV para cada fila de su ronda y su tamaño.
- [Código](grh_jacobi_benchmark.py) · [540 mediciones emparejadas en CSV](grh_jacobi_timings.csv)

El mayor ahorro con una lista preparada aparece en los módulos estructurados. En cambio, el coste de cribar hasta la cota completa crece con el tamaño y domina las búsquedas aisladas. Estos datos evalúan un prototipo en Python y el punto de equilibrio estimado para este entorno. Queda comparar con un backend compilado, medir búsquedas aisladas directamente y contrastar los umbrales con lotes reales de esos tamaños.
