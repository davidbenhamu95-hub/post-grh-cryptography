# GRH de Dirichlet y busqueda de no residuos cuadraticos

Informe del experimento piloto, 27 de noviembre de 2026.

## Alcance formal

Levent Alp�ge anunci� el 20 de noviembre una prueba formalizada en Lean de RH y de GRH para funciones L de Dirichlet. La comprobaci�n de Andrew Sutherland reprodujo el archivo y contrast� sus cinco enunciados con Comparator y con verificadores independientes. La p�gina de Clay todav�a clasifica el problema como �Active�.

- Anuncio original: https://alpo.ge/remark.pdf
- Verificaci�n independiente: https://math.mit.edu/~drew/grh/
- Enunciados: https://github.com/Hertaspace/alpoge-rh-lean-verification#main-theorems
- Repositorio comunitario: https://github.com/leanprover-community/riemann-hypothesis
- Estado institucional: https://www.claymath.org/millennium/riemann-hypothesis/

El enunciado de Dirichlet cuantifica sobre todos los m�dulos positivos y todos sus caracteres complejos. Si L(s, ?) se anula en 0 < Re(s) < 1, entonces Re(s) = 1/2. Esto cubre caracteres primitivos e imprimitivos. En particular, mediante la factorizaci�n de la zeta de Dedekind de una extensi�n abeliana de Q en funciones L de Dirichlet, cubre ese caso de RH para zetas de Dedekind. Para un campo general o para una familia automorfa hace falta justificar la reducci�n correspondiente. ERH tiene un significado que depende de la referencia.

## Garant�a y prueba del filtro

La cota expl�cita de Bach aplicada al subgrupo de cuadrados de (Z/pZ)* da, bajo GRH de Dirichlet, un menor no residuo de tama�o a lo sumo 2 log�(p), con logaritmo natural. La dependencia en este caso es GRH de Dirichlet para el car�cter cuadr�tico. Referencia: https://doi.org/10.1090/S0025-5718-1990-1023756-8

Sea r el menor no residuo para un primo impar p. Existe porque el mapa de elevar al cuadrado en (Z/pZ)* tiene n�cleo {1, -1} y por tanto solo la mitad de los elementos son cuadrados. Si r = ab con 1 < a,b < r, ambos factores ser�an residuos por minimalidad y su producto tambi�n ser�a residuo. Por contradicci�n, r es primo. Recorrer en orden los primos y verificar cada candidato con el criterio de Euler devuelve exactamente r. El filtro y la correcci�n del resultado son elementales.

Escribiendo B = min(p - 1, floor(2 log�(p))), bajo GRH la b�squeda de enteros realiza como m�ximo B - 1 evaluaciones, y la b�squeda sobre primos realiza como m�ximo p(B). Para N = ceil(log2(p)), cada evaluaci�n usa O(N) multiplicaciones modulares por exponenciaci�n binaria. Una criba de Erat�stenes para los candidatos hasta B cuesta O(B log log B) operaciones de marcado y O(B) espacio, y la misma lista sirve para todos los m�dulos cuyo l�mite cabe en ella.

## Reproducci�n

Ejecutar con Python 3.12: python grh_pilot.py > grh_pilot_raw.csv

El piloto enumera por criba todos los primos impares menores que un mill�n. Los dos m�todos usan el mismo evaluador y el mismo conjunto de m�dulos. El programa compara las respuestas para todos los m�dulos y valida el resultado con una enumeraci�n independiente de cuadrados para los primos menores que 1000. El CSV adjunto contiene una fila por m�dulo. Para el subconjunto p = 1 mod 120, los enteros 2, 3 y 5 son residuos por reciprocidad cuadr�tica, de modo que proporciona un contraste estructurado.

| M�dulos | M�todo | N | Llamadas totales | Mediana | P95 | M�ximo |
|---|---|---:|---:|---:|---:|---:|
| Todos | Enteros | 78497 | 207714 | 1 | 10 | 42 |
| Todos | Primos | 78497 | 156295 | 1 | 5 | 14 |
| p = 1 mod 120 | Enteros | 2426 | 22246 | 6 | 18 | 36 |
| p = 1 mod 120 | Primos | 2426 | 11978 | 4 | 8 | 12 |

El mayor menor no residuo observado fue 43, alcanzado por primera vez en p = 366791. El ahorro de llamadas fue del 24,8 % en el conjunto completo y del 46,2 % en el subconjunto estructurado. La mediana global sigui� siendo una llamada. Los estad�sticos describen la poblaci�n finita enumerada.

## Interpretaci�n

El experimento a�sla el efecto de eliminar candidatos compuestos. La cota anal�tica acota el peor caso y por s� sola no cambia el trabajo de una b�squeda que se detiene en cuanto encuentra un no residuo. El ahorro de llamadas omite el coste de criba y la variaci�n del coste de cada exponenciaci�n con la base. El rango exhaustivo abarca hasta 20 bits. Falta medir tiempo, memoria y punto de equilibrio con tama�os grandes y comparar contra un s�mbolo de Jacobi optimizado. Tampoco se ha establecido novedad para el filtro de candidatos primos.

La oportunidad experimental es determinar si amortizar la criba en lotes acelera el c�lculo del menor no residuo en una biblioteca optimizada. La comparaci�n debe distinguir el menor no residuo de cualquier no residuo. Para este �ltimo, el muestreo uniforme en las clases no nulas ya necesita dos intentos de media porque la mitad de las clases son no residuos.
