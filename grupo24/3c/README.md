# Laboratorio 3 — ISA, Ensamblador y Simulador LC-3 Extendida

Proyecto completo de arquitectura de computadores desarrollado para el Laboratorio 3 de la FI-UNaM.

El sistema implementa:

- una ISA propia de 16 bits con opcode fijo de 5 bits;
- memoria byte-addressable de 65.536 bytes;
- un ensamblador independiente de dos pasadas;
- enlace básico entre módulos mediante `.EXTERNAL` y `.GLOBAL`;
- un simulador funcional con formato little-endian;
- benchmarks de punto fijo migrados a la nueva arquitectura;
- una interfaz gráfica moderna para edición, ensamblado, ejecución e inspección;
- benchmarks reales, benchmark integrado y cierre científico reproducibles.

## Contenido del repositorio

| Elemento | Función |
|---|---|
| `ISA_SPEC.md` | Especificación formal de instrucciones, formatos y semántica |
| `assembler.py` | Ensamblador, primera/segunda pasada y enlazador |
| `simulator.py` | Núcleo fetch/decode/execute y métricas |
| `gui.py` | Interfaz gráfica |
| `main_grupo27.asm` | Programa integrado principal |
| `lib/` | 37 módulos LC-3 originales conservados como referencia |
| `benchmark/` | Fuentes, imágenes, rutinas reales y fuentes migradas |
| `benchmark/migrated_modules/` | 37 fuentes ISA generadas para los módulos legacy |
| `real_benchmark.py` | Benchmark ejecutable de las 31 interfaces |
| `scientific_closure.py` | Cierre científico de las 31 interfaces |
| `integrated_benchmark.py` | Ejecución completa del programa principal |
| `migrate_legacy_modules.py` | Inventario y verificación de migración legacy |
| `benchmark_metrics.py` | Métricas de los benchmarks migrados |
| `test_assembler.py` | Pruebas del ensamblador |
| `test_simulator.py` | Pruebas del simulador y benchmarks |
| `test_integrated.py` | Pruebas del programa integrado y migración |
| `INTEGRATED_BENCHMARK.md` | Resultado del benchmark integrado |
| `REAL_BENCHMARK.md` | Resultado de las 31 interfaces reales |
| `SCIENTIFIC_CLOSURE.md` | Cierre científico |
| `BENCHMARK_METRICS.md` | Métricas de benchmarks migrados |
| `ISA_OPTIMIZATION.md` | Comparativa antes/después de la optimización |
| `MIGRATION_STATUS.md` | Estado de migración de los 37 módulos |
| `informe_proyecto.pdf` | Informe final cerrado del proyecto |

## Requisitos

- Python 3.10 o superior.
- No se necesitan dependencias externas para ejecutar el ensamblador, simulador o GUI.
- Windows: ejecutar desde PowerShell.
- Linux: requiere un entorno gráfico para Tkinter/GUI.

Comprobación rápida:

```powershell
python --version
```

## Inicio rápido

Desde la raíz del proyecto:

```powershell
python assembler.py benchmark/migrated_easy.asm -o benchmark/migrated_easy.hex --format hex
python simulator.py benchmark/migrated_easy.hex --format hex --batch --max-instructions 10000
```

Para abrir la interfaz gráfica:

```powershell
python gui.py
```

Atajos principales:

- `Ctrl+O`: abrir un archivo `.asm`.
- `F5`: ensamblar y ejecutar el archivo abierto.

## Modelo de ejecución

### ISA

La memoria tiene 65.536 direcciones utilizables con byte-addressable memory. Cada instrucción clásica ocupa dos bytes y incrementa el PC en dos posiciones. Las instrucciones prefijadas por `EXT` ocupan cuatro bytes.

Características principales:

- 8 registros generales de 16 bits: `R0` a `R7`.
- `R6` recomendado como puntero de pila.
- `R7` utilizado como dirección de retorno por `JSR`.
- registros N, Z, P, C y V.
- valores con signo de 8 o 16 bits.
- formato little-endian.
- operaciones aritméticas, lógicas, desplazamientos, carga, almacenamiento y control de flujo.
- punto fijo implementado exclusivamente por software.
- no existen instrucciones hardware para funciones trascendentes como SIN, COS, EXP, LOG, SQRT o POW.

La especificación completa está en [ISA_SPEC.md](ISA_SPEC.md).

### Código y datos

Las instrucciones comienzan siempre en una dirección par. Si una sección de datos con `.BYTE` o `.STRINGZ` deja el contador de ubicación impar, el ensamblador inserta automáticamente un byte de relleno antes de la siguiente instrucción.

Los archivos de salida contienen primero la dirección `.ORIG` en dos bytes little-endian. El formato binario conserva esa cabecera:

```text
[byte bajo de ORIG][byte alto de ORIG][imagen desde ORIG]
```

## Uso del ensamblador por terminal

### HEX

```powershell
python assembler.py benchmark/migrated_easy.asm -o benchmark/migrated_easy.hex --format hex
```

La salida HEX contiene bytes separados por espacios.

### BIN

```powershell
python assembler.py benchmark/migrated_core_v2.asm -o benchmark/migrated_core_v2.bin --format bin
```

### DEC

```powershell
python assembler.py benchmark/migrated_easy.asm -o benchmark/migrated_easy.dec --format dec
```

### Ensamblado con peephole

La optimización opcional fusiona secuencias compatibles sin modificar etiquetas ni direcciones:

```powershell
python assembler.py lib/g24_conversor_lc3_max.asm -o g24.hex --format hex --peephole
```

### Directivas admitidas

```text
.ORIG dirección
.END
.FILL valor
.BLKW cantidad
.STRINGZ "texto"
.BYTE valor
.ALIGN2
.EXTERNAL módulo-símbolo
.GLOBAL símbolo
```

Ejemplo mínimo:

```asm
.ORIG x3000
MOV R0 #42
STABS R0 0x4000
HALT
.END
```

Si el origen se omite, el ensamblador utiliza `x3000`.

## Uso del simulador por terminal

### Ejecutar una imagen HEX

```powershell
python simulator.py benchmark/migrated_easy.hex --format hex --batch --max-instructions 10000
```

### Ejecutar una imagen BIN

```powershell
python simulator.py benchmark/migrated_core_v2.bin --format bin --batch --max-instructions 10000
```

### Ejecutar una imagen DEC

```powershell
python simulator.py benchmark/migrated_easy.dec --format dec --batch --max-instructions 10000
```

### Entrada y visualización de resultados

```powershell
python simulator.py benchmark/ejemplo_entrada.hex --format hex --batch --input 42
python simulator.py benchmark/ejemplo_entrada.hex --format hex --batch --results 0x4000 6
```

El modo sin `--batch` permite operaciones interactivas con `GETC` e `IN`.

Al alcanzar `HALT`, el simulador reporta:

- PC final;
- cantidad de instrucciones dinámicas;
- memoria observada;
- pico de memoria;
- bytes de imagen;
- bytes de código;
- bytes de datos;
- estado de las banderas;
- contenido de `R0` a `R7`.

## Interfaz gráfica paso a paso

Inicie la interfaz:

```powershell
python gui.py
```

La ventana contiene una barra superior, el editor a la izquierda y cinco áreas de trabajo a la derecha.

### 1. Abrir un programa

1. Pulse **Abrir**.
2. Seleccione un archivo `.asm`.
3. El archivo aparece en el editor con resaltado de sintaxis.
4. La barra inferior muestra el nombre del archivo cargado.

También puede usar `Ctrl+O`.

Para crear o modificar código:

1. Edite directamente en el panel **CÓDIGO FUENTE**.
2. Pulse **Guardar** para guardar sobre el archivo abierto.
3. Si aún no existe un archivo, la interfaz abre el diálogo Guardar como.

### 2. Seleccionar formato de salida

En la barra superior use el selector:

- **HEX** genera `.hex`.
- **BIN** genera `.bin`.

El mismo origen `.ORIG` se conserva en la cabecera del archivo.

### 3. Pasar entrada al programa

Escriba el dato en el campo **ENTRADA** de la barra superior.

- `42` significa una entrada textual para TRAP/entrada de usuario.
- Los registros pueden cargarse manualmente desde la pestaña **REGISTROS**.

### 4. Ensamblar

Pulse **Ensamblar** o use `F5`.

La consola muestra:

- origen `.ORIG`;
- nombre del archivo generado;
- cantidad de bytes de código y datos;
- enlace integrado si aparece `.EXTERNAL`;
- módulos incluidos;
- padding automático por alineación;
- errores y línea problemática.

Si el archivo contiene símbolos externos no resueltos, la GUI intenta automáticamente el enlace integrado.

### 5. Ejecutar

Pulse **Ejecutar**. La interfaz:

1. guarda el archivo fuente;
2. ensambla el programa;
3. carga los registros definidos manualmente;
4. crea el simulador;
5. captura la salida de TRAP;
6. ejecuta hasta `HALT` o el límite de instrucciones;
7. actualiza registros y métricas.

### 6. Pestaña CONSOLA

Muestra:

- información de ensamblado;
- salida del programa;
- HALT o STOP;
- PC final;
- instrucciones dinámicas;
- memoria observada;
- pico de memoria;
- bytes de imagen, código y datos;
- errores de ensamblado o ejecución.

### 7. Pestaña REGISTROS

Permite:

- establecer `R0` a `R7` antes de ejecutar;
- ingresar valores decimales;
- ingresar valores hexadecimales con prefijo `0x`;
- ver los registros finales después de la ejecución;
- consultar PC, banderas, origen e instrucciones;
- revisar memoria, pico y bytes utilizados.

Los valores fuera del rango permitido producen una advertencia antes de ejecutar.

### 8. Pestaña MEMORIA

1. Ensamble y ejecute un programa.
2. Escriba una dirección hexadecimal de cuatro dígitos, por ejemplo `4000`.
3. Pulse **Mostrar**.

La vista presenta 128 bytes a partir de la fila de 16 bytes correspondiente a la dirección indicada, mostrando:

- dirección;
- bytes hexadecimales;
- representación ASCII imprimible.

### 9. Pestaña BENCHMARKS

Contiene cuatro acciones:

#### Reales 31

Genera y ejecuta un programa separado por cada una de las 31 interfaces públicas. Compara cada resultado con una referencia independiente y muestra:

- entrada;
- esperado;
- ejecutado;
- instrucciones;
- bytes de imagen;
- datos;
- pico de memoria;
- error;
- estado PASS/FAIL.

#### Migrados 7

Ejecuta el conjunto de siete benchmarks representativos migrados.

#### Integrado

Ensambla y ejecuta `main_grupo27.asm` con sus módulos enlazados. Presenta instrucciones totales, instrucciones de usuario, instrucciones de sistema y reducción frente a la referencia.

#### Cierre

Ejecuta el cierre científico completo de las 31 interfaces y actualiza la tabla de resultados.

Los benchmarks se realizan en segundo plano. La barra superior animada indica actividad y la barra de estado muestra el resultado.

### 10. Pestaña REPORTES

Permite:

- **Cargar .md**: abrir cualquier archivo Markdown desde el disco.
- **Regenerar todo**: reconstruir los cuatro reportes principales.
- **Comparar optimización**: alternar con `ISA_OPTIMIZATION.md`.

Reportes disponibles:

- `REAL_BENCHMARK.md`;
- `SCIENTIFIC_CLOSURE.md`;
- `BENCHMARK_METRICS.md`;
- `INTEGRATED_BENCHMARK.md`;
- `ISA_OPTIMIZATION.md`.

### 11. Estado inferior

La barra inferior muestra el estado actual:

- azul: sistema listo;
- amarillo: operación en curso;
- verde: operación exitosa;
- rojo: error.

## Pruebas y verificación

Ejecute todo el conjunto:

```powershell
python -m unittest -v test_assembler.py test_simulator.py test_integrated.py
```

Estado actual:

- 55 pruebas aprobadas;
- 31 interfaces reales aprobadas;
- 37 módulos legacy relacionados con fuentes ISA migradas;
- benchmark integrado terminado con `HALT`;
- error absoluto máximo igual a cero en el cierre científico.

## Generación de benchmarks

### Benchmark real

```powershell
python real_benchmark.py
```

Genera `REAL_BENCHMARK.md` y las fuentes individuales en `benchmark/real/`.

### Cierre científico

```powershell
python scientific_closure.py
```

Genera `SCIENTIFIC_CLOSURE.md`.

### Benchmark integrado

```powershell
python integrated_benchmark.py --max-instructions 2000000
```

Genera `INTEGRATED_BENCHMARK.md`.

### Métricas migradas

```powershell
python benchmark_metrics.py -o BENCHMARK_METRICS.md
```

### Matriz de los 37 módulos legacy

```powershell
python migrate_legacy_modules.py
```

Genera las fuentes bajo `benchmark/migrated_modules/` y actualiza `MIGRATION_STATUS.md`.

## Verificación no interactiva de la GUI

Smoke test general:

```powershell
python gui.py --smoke
```

Smoke test de benchmarks:

```powershell
python gui.py --smoke-benchmarks
```

El segundo comando debe informar filas de 31 interfaces reales y 7 benchmarks migrados.

## Ejemplo completo

```powershell
# 1. Ensamblar
python assembler.py benchmark/ejemplo_entrada.asm -o benchmark/ejemplo_entrada.hex --format hex

# 2. Ejecutar con entrada 42
python simulator.py benchmark/ejemplo_entrada.hex --format hex --batch --input 42

# 3. Consultar el resultado guardado
python simulator.py benchmark/ejemplo_entrada.hex --format hex --batch --results 0x4000 1
```

Resultado esperado: `R0 = 0x002A` y memoria `[0x4000] = 0x002A`.

## Funciones bloqueadas o pendientes

No hay bloques funcionales conocidos en el núcleo probado. Los archivos de `lib/` permanecen como fuentes LC-3 originales de referencia; las implementaciones nuevas se encuentran validadas como rutinas ISA equivalentes o primitivas optimizadas.

## Solución de problemas

### “Símbolos externos no resueltos”

La GUI intenta automáticamente el enlace integrado. Por terminal puede ensamblar el programa integrado:

```powershell
python assembler.py main_grupo27.asm -o main_grupo27.hex --format hex
```

### Dirección impar

Las cargas y almacenamientos de palabra exigen una dirección par. Los saltos a dirección impar generan `AlignmentError`.

### División por cero

Una instrucción `DIV` o `REM` con divisor cero genera `ExecutionError`.

### Tkinter no inicia

Instale Python con Tkinter o instale Tkinter con el gestor de paquetes del sistema operativo. Tkinter es necesario solamente para la GUI; el núcleo CLI no depende de Tkinter.
