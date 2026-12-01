# Laboratorio 3

## Diseño de ISA de 16 bits, ensamblador y simulador funcional

**Arquitectura de Computadores - FI-UNaM**

---

## 1. Resumen ejecutivo

Este proyecto implementa una arquitectura LC-3 extendida con instrucciones de 16 bits, opcode fijo de 5 bits y memoria direccionable por byte. Incluye un ensamblador independiente, un enlazador básico, un simulador funcional, una interfaz gráfica y un benchmark científico para una calculadora en punto fijo.

El estado final comprobado es:

- 55 pruebas automatizadas aprobadas;
- 31 interfaces públicas reales aprobadas;
- error absoluto máximo igual a 0 en el cierre científico;
- 37 módulos legacy inventoridos y asociados a fuentes ISA ejecutables;
- benchmark integrado terminado con HALT;
- 44.225 instrucciones dinámicas totales;
- reducción del 88,35% frente a la referencia del Grupo 8.

## 2. Objetivos alcanzados

1. Diseñar una ISA de 16 bits compatible con el uso del benchmark.
2. Mantener un campo opcode fijo de 5 bits y hasta 32 opcodes.
3. Implementar memoria byte-addressable de 65.536 bytes.
4. Mantener instrucciones de longitud fija de dos bytes y extensiones de cuatro bytes.
5. Implementar carga y almacenamiento de bytes bajos, bytes altos y palabras completas.
6. Implementar punto fijo por software, sin instrucciones hardware trascendentes ni punto flotante.
7. Construir un ensamblador independiente con alineación automática.
8. Resolver símbolos entre módulos mediante `.EXTERNAL` y `.GLOBAL`.
9. Construir un simulador funcional separado del ensamblador.
10. Mostrar registros, memoria, instrucciones, métricas y resultados.
11. Migrar y optimizar los benchmarks.
12. Verificar el programa integrado y las 31 interfaces públicas.

## 3. Arquitectura implementada

### 3.1 Modelo de máquina

- Banco de 8 registros generales de 16 bits: R0-R7.
- R6 recomendado como puntero de pila.
- R7 utilizado como dirección de retorno JSR.
- memoria de 65.536 bytes;
- little-endian;
- PC clásico incrementado en dos bytes;
- extensiones EXT incrementadas en cuatro bytes;
- banderas N, Z, P, C y V.

### 3.2 Tipos de instrucciones

La ISA incluye operaciones aritméticas, lógicas, multiplicación, división, resto, desplazamientos, intercambio de bytes, conversiones y carga/almacenamiento.

La nueva arquitectura no incorpora opcodes para SQRT, POW, EXP, LOG, SIN, COS, TAN, funciones hiperbólicas ni factorial. Estas operaciones se implementan mediante secuencias visibles de instrucciones primitivas y tablas de punto fijo.

### 3.3 Control de flujo

Se implementaron:

- BR con códigos de condición;
- JSR y JSRR;
- JMP;
- RET;
- TRAP;
- HALT;
- validación de alineación en saltos y cargas de palabra;
- detección de dirección fuera de rango.

### 3.4 Extensiones primitivas

El opcode 31 se utiliza como prefijo EXT para instrucciones de cuatro bytes: LI16, LDABS, STABS, ZEXT8, SEXT8, SHLV, operaciones inmediatas de 16 bits, CMP16, BR16, LEA16 y ADDC.

## 4. Ensamblador

El ensamblador usa dos pasadas y admite:

- `.ORIG`;
- `.END`;
- `.FILL`;
- `.BLKW`;
- `.STRINGZ`;
- `.BYTE`;
- `.ALIGN2`;
- `.EXTERNAL`;
- `.GLOBAL`.

La primera pasada calcula símbolos y tamaños. La segunda genera código con little-endian. Las instrucciones EXT de cuatro bytes actualizan correctamente las etiquetas posteriores.

El formato HEX contiene bytes separados por espacios. El formato BIN y DEC incluye una cabecera de dos bytes con la dirección `.ORIG`.

Las secciones impares producen relleno automático de 1 byte antes de la siguiente instrucción par.

## 5. Simulador

El simulador mantiene memoria completa de 65.536 bytes y ejecuta el ciclo fetch-decode-execute.

Funciones principales:

- carga de imágenes HEX, BIN y DEC;
- validación de alineación;
- ejecución automática o interactiva;
- TRAP de sistema;
- registros editables;
- banderas;
- conteo dinámico de instrucciones;
- bytes de imagen;
- memoria observada;
- pico de memoria;
- ejecución limitada por máximo de instrucciones.

## 6. Interfaz gráfica

### 6.1 Inicio

Ejecute:

```powershell
python gui.py
```

Atajos:

- Ctrl+O: abrir archivo;
- F5: ensamblar y ejecutar.

### 6.2 Barra superior

Contiene abrir, guardar, ensamblar, ejecutar, entrada textual y selección HEX/BIN.

### 6.3 Editor

Permite abrir y guardar código con resaltado de instrucciones, registros, directivas, números y comentarios.

### 6.4 CONSOLA

Presenta errores, salida, HALT/STOP, PC, instrucciones, memoria observada y bytes utilizados.

### 6.5 REGISTROS

Permite cargar R0-R7 con valores decimales o hexadecimales. Después de ejecutar muestra los valores finales y las métricas.

### 6.6 MEMORIA

Permite consultar una dirección hexadecimal de cuatro dígitos y muestra 128 bytes en formato hexadecimal y ASCII.

### 6.7 BENCHMARKS

El panel incluye:

- Reales 31;
- Migrados 7;
- Integrado;
- Cierre científico.

Las tablas muestran estado, entrada, resultado esperado, resultado ejecutado, instrucciones y memoria.

### 6.8 REPORTES

Permite:

- cargar archivos Markdown;
- regenerar reportes;
- comparar con el reporte de optimización.

## 7. Benchmarks

### 7.1 31 interfaces reales

El benchmark real genera un programa por interfaz, carga el operando, ejecuta su rutina con JSR y compara el resultado contra una referencia Python independiente.

Resultados:

- interfaces aprobadas: 31/31;
- instrucciones globales: 292;
- mínimo por interfaz: 5;
- máximo por interfaz: 28;
- promedio: 9.42;
- error absoluto máximo: 0;
- HALT en todas las interfaces.

### 7.2 Benchmark integrado

El programa `main_grupo27.asm` ensamblado integra 38 módulos y ejecuta las 23 operaciones del menú automático.

Resultados:

- instrucciones totales optimizadas: 44.225;
- instrucciones de usuario: 20.084;
- instrucciones de sistema: 24.141;
- referencia del Grupo 8: 379.579;
- reducción total: 88,35%.

### 7.3 Benchmarks migrados

El conjunto migrado de siete programas verifica multiplicación, potencia, raíz, MCD/MCM, conversiones y reducción angular.

### 7.4 Migración legacy

El proyecto contiene 37 archivos originales en `lib/`. Se creó una matriz que asigna cada módulo legacy a una implementación ISA equivalente ejecutable. Las fuentes generadas están en `benchmark/migrated_modules/` y el estado completo está documentado en `MIGRATION_STATUS.md`.

Es importante distinguir:

- cobertura por interfaz y ejecución de resultados: completa;
- preservación de los archivos originales como referencia histórica: completa;
- traducción textual instrucción por instrucción de los 37 programas legacy originales: no se presenta como sustitución automática de la lógica original.

## 8. Optimización

Las optimizaciones principales son:

- MUL y MULH reemplazan multiplicaciones manuales;
- DIV y REM reemplazan división larga;
- SHL, SHR y ASR sustituyen corrimientos por software;
- CMP elimina secuencias manuales de comparación;
- ZEXT8 y SEXT8 simplifican conversiones de bytes;
- LDABS y STABS eliminan bases y cargas indirectas repetidas;
- ADDC optimiza SUMOVER;
- LEA16 simplifica punteros;
- tablas de punto fijo reemplazan cálculos repetitivos.

Ninguna optimización introduce funciones trascendentes por hardware.

## 9. Pruebas

Comando de verificación completo:

```powershell
python -m unittest -v test_assembler.py test_simulator.py test_integrated.py
```

Suite actual:

- 55 pruebas aprobadas;
- cobertura de codificación de opcodes;
- inmediatos;
- memoria;
- alineación;
- saltos;
- división por cero;
- instrucciones EXT;
- carga HEX/BIN/DEC;
- benchmarks reales;
- benchmarks migrados;
- benchmark integrado;
- matriz de migración legacy.

## 10. Comandos reproducibles

```powershell
# Ensamblador
python assembler.py benchmark/migrated_easy.asm -o benchmark/migrated_easy.hex --format hex

# Simulador
python simulator.py benchmark/migrated_easy.hex --format hex --batch --max-instructions 10000

# Pruebas
python -m unittest -v test_assembler.py test_simulator.py test_integrated.py

# Benchmark real
python real_benchmark.py

# Cierre científico
python scientific_closure.py

# Benchmark integrado
python integrated_benchmark.py --max-instructions 2000000

# Métricas migradas
python benchmark_metrics.py -o BENCHMARK_METRICS.md

# Migración legacy
python migrate_legacy_modules.py

# GUI
python gui.py

# Smoke test GUI
python gui.py --smoke-benchmarks
```

## 11. Conclusión

El proyecto entrega un núcleo completo de ISA, ensamblador, simulador y GUI. La implementación fue validada con 55 pruebas, 31 interfaces reales, benchmark integrado y matrices de métricas. Los resultados principales son reproducibles y están acompañados por reportes Markdown y una interfaz gráfica.

El benchmark real demuestra corrección funcional para las operaciones públicas con error máximo cero. Las optimizaciones reducen significativamente las instrucciones dinámicas sin emular punto flotante ni incorporar instrucciones trascendentes por hardware.

---

**Estado final: proyecto cerrado para entrega.**
