# UPSE — Laboratorio Hamming (7,4)

## Ejecución
Requiere Python 3. Ejecutar `python hamming.py`. Para pruebas: `python -m pip install pytest` y `python -m pytest -v`.

## Arquitectura
`codificar` genera paridad par en posiciones 1, 2 y 4. `CanalHalfDuplex` simula transmisiones secuenciales A→B y B→A e invierte un bit aleatorio. `sindrome` calcula la posición mediante S1+2*S2+4*S3. `decodificar` corrige el bit y extrae los datos. `experimento` agrega errores antes y después de corregir. Es una simulación lógica secuencial, no un enlace físico ni una implementación concurrente.

## Resultados verificados
131 pruebas pytest aprobadas: 112 casos de error individual, 16 sin error y 3 adicionales. En 1000 bloques (7000 bits), 1000 errores iniciales y 0 finales: BER 14,2857% y 0%. Se introduce exactamente un error por bloque.

## Análisis
La redundancia de tres bits permite corregir un error individual por palabra. La distancia mínima es 3. El decodificador no distingue de manera fiable errores dobles de errores simples; para detección de errores dobles junto con corrección simple se requiere paridad adicional (SECDED). La eficiencia de código es 4/7 = 57,14%. Los resultados corresponden a la simulación, no a mediciones de una red real.
