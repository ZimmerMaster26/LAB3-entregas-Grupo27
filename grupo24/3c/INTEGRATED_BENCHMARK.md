# Benchmark integrado Grupo 27

Fuente: `main_grupo27.asm`
Módulos enlazados: 38
Origen: 0x3000; imagen: 19006 bytes

| Métrica | Optimizado | Referencia G8 | Ahorro | Reducción |
|---|---:|---:|---:|---:|
| Instrucciones totales | 44225 | 379579 | 335354 | 88.35% |
| Instrucciones de usuario | 20084 | 357505 | 337421 | 94.38% |
| Instrucciones de SO | 24141 | 22074 | -2067 | -9.36% |

La ejecución usa el modo automático de `main_grupo27.asm` y termina en HALT.
La partición usuario/SO se calcula por rangos de direcciones de código:
módulos G27 de interfaz, E/S y conversión se contabilizan como SO; el resto
de módulos y el programa principal se contabilizan como usuario.
La extensión `ADDC` reduce `SUMOVER` a una sola instrucción y el etiquetado
dinámico de punteros (`LEA16`) elimina los ajustes manuales de direcciones.
Las rutinas de seno usan `MUL`/`MULH`/`DIV`/`REM` y desplazamientos nativos en
lugar de bucles de suma/resta o bit a bit; la conversión decimal calcula la
fracción escalada con multiplicaciones nativas. El SO incluye la salida verbose
y las conversiones decimales de las 23 operaciones; por eso su costo no es
directamente comparable con la referencia.

## Salida de la calculadora

```text
\n\n==REDUCCION DE ARGUMENTO (CORDIC)==\n(Q3.12) 0
(Q3.12) 0
\n\n==SENO TRIGONOMETRICO (TAYLOR)==\n(int) 6
(Q3.12) 0
\n\n==SENO TRIGONOMETRICO (TABLE)==\n(Q3.12) 0
(Q1.14) 0
\n\n==SENO TRIGONOMETRICO (CHEVYSHEV-PADE)==\n(Q3.12) 0
(Q1.14) 0
\n\n==COSENO TRIGONOMETRICO (TABLE)==\n(Q3.12) 0
(Q1.14) 0
\n\n==EXPRESION CON BASE (HEX)==\n(int) 1
0x053E\n\n==EXPRESION CON BASE (BIN)==\n(int) -
0b11111011\n\n==RAIZ CUADRADA (NON RESTORING)==\n(Q7.8) 0
(Q6.9) 0
\n\n==RAIZ CUADRADA (NEWTON-RAPHSON)==\n(Q15.16) 4
(Q15.16) 0
\n\n==EXPONENCIACION==\n(Q3.12) 0
(Q7.8) 0
\n\n==POTENCIACION (MULTIPLICACIONES SUCESIVAS)==\n(Q7.8) -
(int) 5
(Q7.8) -
\n\n==POTENCIACION (EXPONENCIACION BINARIA)==\n(int) -
(int) 5
(int) -
\n\n==MULTIPLICACION (CORDIC)==\n(Q7.8) 0
(Q7.8) -
(Q7.8) -
\n\n==MULTIPLICACION (BASIC)==\n(Q7.8) 0
(Q7.8) -
(Q15.16) -
\n\n==MULTIPLICACION (BOOTH)==\n(Q7.8) 0
(Q7.8) -
(Q7.8) -
\n\n==DIVISION (LONG DIVISION)==\n(Q7.8) 0
(Q7.8) 0
(Q7.8) 0
\n\n==DIVISION (NEWTON-RAPHSON)==\n(Q7.8) 0
(Q7.8) 0
(Q7.8) 0
\n\n==DIVISION (CORDIC)==\n(Q0.15) 0
(Q0.15) 0
(Q0.15) 0
\n\n==LOGARITMO== (BORCHARDT)\n(Q8.7) 0
(Q8.7) 0
\n\n==LOGARITMO== (CORDIC)\n(Q3.12) 0
(Q3.12) -
\n\n==MAXIMO COMUN DIVISOR==\n(int) 4
(int) 1
(int) 2
\n\n==MINIMO COMUN MULTIPLO==\n(int) 1
(int) 3
(int) 6
\n\n==Q3.12 -> Q7.8==\n(Q3.12) 0
(Q7.8) 0
```
