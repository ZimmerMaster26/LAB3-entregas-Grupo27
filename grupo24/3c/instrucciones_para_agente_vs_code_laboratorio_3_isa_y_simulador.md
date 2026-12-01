# Guía de Desarrollo y Planificación por Fases: Diseño de ISA (5-bit Opcode), Ensamblador y Simulador Funcional (LC-3 Extendida)

## 1. Rol y Contexto del Proyecto
Actuarás como un **Ingeniero Senior de Arquitectura de Computadoras y Sistemas de Bajo Nivel**. Tu objetivo es asistir en el desarrollo integral del **Laboratorio N° 3 (Arquitectura de Computadoras - FI-UNaM)** a partir de una base de código existente compuesta por múltiples archivos en lenguaje assembly (`.asm`) de la arquitectura **LC-3 original** que conforman el **Benchmark unificado (Calculadora en Punto Fijo)**.

El proyecto consiste en evolucionar la arquitectura LC-3 de 4 bits de opcode (direccionable por palabra) hacia una **nueva ISA de 16 bits con opcode fijo de 5 bits y direccionamiento a nivel de byte (*byte-addressable*)**, construyendo además:
1. Un **Ensamblador y Enlazador (*Assembler/Linker*)** independiente para la nueva ISA.
2. Un **Simulador Funcional (Núcleo de Ejecución)** independiente que ejecute el código máquina generado y reporte métricas de desempeño.
3. La **migración y optimización del Benchmark `.asm`** hacia la nueva ISA para maximizar el desempeño (menor cantidad de instrucciones ejecutadas, bajo uso de memoria y alta precisión en punto fijo).

---

## 2. Reglas de Gobernanza, Seguridad y Flujo de Trabajo Agéntico
Dado que estás operando en modo agéntico local dentro de Visual Studio Code, debes cumplir estrictamente las siguientes normas de seguridad y calidad de ingeniería:

1. **Ejecución Controlada por Fases (*Stop Gates*):** Este plan está dividido en **5 fases secuenciales (Fase 0 a Fase 4)**. **ESTÁ PROHIBIDO avanzar automáticamente de una fase a la siguiente.** Al finalizar cada fase, debes detenerte, presentar un resumen estructurado de los cambios realizados, mostrar los resultados de las verificaciones y **esperar la aprobación explícita del usuario** antes de continuar.
2. **Prohibición de Acciones Destructivas:** Nunca elimines archivos originales del benchmark ni ejecutes comandos de sistema destructivos sin confirmación explícita. Trabaja siempre preservando respaldos o mediante ramas/commits en Git.
3. **Control de Versiones (Git):** Antes de iniciar modificaciones sustanciales en cada fase, verifica el estado del repositorio (`git status`) y sugiere o realiza commits atómicos descriptivos al cierre de cada etapa validada.
4. **Cero *"Vibe Coding"* (Validación Rigurosa):** No des por terminado ningún módulo solo porque compila o no arroja errores de sintaxis. Debes diseñar pruebas unitarias y casos borde (*edge cases*: números negativos, cero, desbordamientos, saltos a direcciones impares, etiquetas externas) para validar la exactitud matemática en punto fijo.

---

## 3. Especificaciones Técnicas y Restricciones Obligatorias

### 3.1. Especificaciones de la Nueva ISA
* **Ancho de Instrucción y Registros:** Instrucciones de longitud fija de $16\text{ bits}$ y banco de registros de propósito general de $16\text{ bits}$ (tienes libertad para definir la cantidad de registros y sus formatos de codificación internos).
* **Campo Opcode:** Fijo de $5\text{ bits}$ (`bits[15:11]`), lo que habilita un total de $2^5 = 32$ instrucciones editables/definibles. No se exige compatibilidad binaria hacia atrás con la LC-3 original, pero **sí se exige cubrir el 100% de su funcionalidad equivalente**.
* **Memoria *Byte-Addressable*:** Espacio de direccionamiento de $2^{16}$ direcciones ($65.536\text{ bytes}$).
  * El contador de programa se incrementa de a dos bytes por instrucción: $PC \leftarrow PC + 2$.
  * **Instrucciones de memoria obligatorias:**
    1. Carga (`LOAD`) de $8\text{ bits}$ en parte baja del registro.
    2. Carga (`LOAD`) de $8\text{ bits}$ en parte alta del registro.
    3. Carga (`LOAD`) de palabra completa de $16\text{ bits}$.
    4. Almacenamiento (`STORE`) de $8\text{ bits}$ desde parte baja del registro.
    5. Almacenamiento (`STORE`) de $8\text{ bits}$ desde parte alta del registro.
    6. Almacenamiento (`STORE`) de palabra completa de $16\text{ bits}$.
* **Tipos de Datos:** Enteros con signo (complemento a dos) de $8\text{ bits}$ y $16\text{ bits}$.
* **Control de Flujo Obligatorio:**
  * Salto condicional (`BR`) basado en códigos de condición `N`, `Z`, `P` (puedes incorporar flags adicionales como `C` de *Carry* o `V` de *Overflow*).
  * Salto a subrutina (`JSR`/`JSRR`) con guardado de dirección de retorno $PC + 2$.
  * Salto incondicional (`JMP`/`RET`) sin guardar $PC + 2$, que permita retornar de subrutinas.
  * Instrucción `TRAP` para llamadas al sistema / finalización (`HALT`).

### 3.2. Prohibiciones Estrictas (Hardware y Aritmética)
* **Prohibición de Instrucciones Complejas por Hardware:** Está **terminantemente prohibido** crear instrucciones de ISA que resuelvan directamente en un paso operaciones matemáticas trascendentes o complejas. Específicamente, **NO** pueden existir opcodes para:
  $$\text{SQRT}, \text{POW}, \text{EXP}, \text{LOG}, \text{SIN}, \text{COS}, \text{TAN}, \text{ASIN}, \text{ACOS}, \text{ATAN}, \text{SINH}, \text{COSH}, \text{TANH}, n!$$
  *(Sí están permitidas instrucciones primitivas de propósito general que aceleren algoritmos de punto fijo, como multiplicación entera/fraccionaria básica, desplazamientos aritméticos/lógicos `SHL`/`SHR`/`ASR`, `SUB`, `CMP`, intercambio de bytes `SWAP`, etc., siempre que quepan en el presupuesto de 32 opcodes).*
* **Prohibición de Punto Flotante:** La calculadora y todas las rutinas del benchmark deben operar exclusivamente en **aritmética de punto fijo de $16\text{ bits}$** (formatos $Q_{m.n}$, por ejemplo $Q_{3.12}$, $Q_{7.8}$, $Q_{1.14}$). No se permite emulación de punto flotante (`IEEE 754`).

### 3.3. Especificaciones del Ensamblador (Programa Independiente)
* Debe ser una herramienta separada del simulador (ej. `assembler.py` o `assembler.cpp`).
* **Entrada:** Archivo(s) fuente en texto plano `.asm`.
* **Directivas requeridas:** Soporte para pseudo-operaciones estándar de LC-3 (`.ORIG`, `.END`, `.FILL`, `.BLKW`, `.STRINGZ`) y **soporte obligatorio para `.EXTERNAL`** para enlazar múltiples módulos del benchmark (rutinas matemáticas + interfaz de calculadora). Puede incluir directivas nuevas (ej. `.BYTE` para datos de $8\text{ bits}$).
* **Alineación Estricta a Direcciones Pares:** Dado que la memoria es *byte-addressable* y cada instrucción mide $2\text{ bytes}$, toda instrucción debe iniciar en una dirección par (bit menos significativo igual a `0`, ej. `0x3000`, `0x3002`). Si una sección de datos intermedia (como una cadena `.STRINGZ` de longitud impar o un `.BYTE`) deja el contador de ubicación (*Location Counter*) en una dirección impar, el ensamblador **debe insertar automáticamente $1\text{ byte}$ de relleno (`NOP` / `0x00`)** antes de la siguiente instrucción.
* **Salida:** Archivo de código máquina en formato **binario o hexadecimal**, donde **los primeros $2\text{ bytes}$ corresponden obligatoriamente a la dirección de origen (`.ORIG`)** del programa.

### 3.4. Especificaciones del Simulador Funcional (Programa Independiente)
* Debe ser un núcleo de ejecución separado del ensamblador (ej. `simulator.py` o `simulator.cpp`). *(Nota: Puede tomarse como inspiración estructural la arquitectura de `lc3_core.py` o `C.cpp` del repositorio de referencia `robertocarballo/LC-3-FIO`, adaptándola completamente a la nueva ISA).*
* **Entrada:** Archivo de código máquina generado por el ensamblador (binario, hexadecimal o decimal; **no se tolera lectura directa de `.asm`**).
* **Validación de Alineación en Ejecución:** Si una instrucción de salto (`BR`, `JMP`, `JSR`, `JSRR`) intenta cargar en el $PC$ una dirección impar, el simulador debe lanzar una **excepción de alineación**, detener la ejecución e imprimir un mensaje descriptivo del error.
* **Salidas y Métricas Obligatorias:** Al finalizar la ejecución (`HALT`), el simulador debe reportar:
  1. **Resultados de los cómputos:** Salidas de la calculadora para cada función evaluada del benchmark.
  2. **Desempeño temporal:** Cantidad total de instrucciones ejecutadas dinámicamente.
  3. **Desempeño espacial:** Uso total de memoria (bytes ocupados por código y datos).

---

## 4. Planificación por Fases y Puntos de Control

Ejecuta este proyecto siguiendo estrictamente las siguientes fases. **Detente al concluir cada fase y espera confirmación.**

---

### FASE 0: Auditoría del Codebase Base y Preparación del Entorno
**Objetivo:** Comprender en profundidad todos los archivos `.asm` provistos en el workspace antes de diseñar o escribir código nuevo.

**Tareas:**
1. Listar y leer todos los archivos `.asm` y documentación presente en el directorio del proyecto.
2. Identificar:
   * El programa principal / interfaz de la calculadora (entrada/salida, paso de parámetros por registros o memoria).
   * Cada subrutina del benchmark (ej. Multiplicación por sumas/shifts/Booth/CORDIC, División, `SQRT`, `LOG`, `EXP`, `SIN`, `COS`, `POW`, conversiones `Q3.12 -> Q7.8`, `DEC -> BIN -> HEX`, `MCD/MCM`).
   * Todas las etiquetas declaradas y referenciadas mediante `.EXTERNAL`.
   * Los formatos de punto fijo ($Q_{m.n}$), rangos de entrada/salida y convenciones de registros utilizadas por cada módulo.
3. Verificar la estructura de Git y crear una rama de trabajo o commit base con el código original intacto.

**Entregable y Punto de Control (STOP):**
* Presenta una tabla resumen de todos los módulos `.asm` encontrados, sus interfaces (registros de entrada/salida, formato $Q$), sus dependencias `.EXTERNAL` y los cuellos de botella algorítmicos detectados (ej. bucles de multiplicación por sumas sucesivas o falta de desplazamientos).
* **DETENTE y espera aprobación para pasar a la Fase 1.**

---

### FASE 1: Diseño Formal de la Nueva ISA (5-bit Opcode) y Estrategia de Optimización
**Objetivo:** Definir la especificación completa del conjunto de instrucciones de $16\text{ bits}$ (hasta 32 opcodes) orientada a acelerar el benchmark auditado en la Fase 0.

**Tareas:**
1. Seleccionar el lenguaje de implementación para el Ensamblador y el Simulador (preferentemente Python 3 o C++ estándar, sin dependencias externas pesadas).
2. Diseñar el mapa completo de opcodes de $5\text{ bits}$ (`00000` a `11111`), especificando para cada instrucción:
   * Mnemónico y sintaxis en assembly.
   * Codificación bit a bit (`[15:11]` opcode + campos de registros, inmediatos y modos de direccionamiento).
   * Semántica exacta (RTL / pseudocódigo), efecto sobre los flags (`N`, `Z`, `P`, y opcionales `C`, `V`) y comportamiento del $PC$ ($PC + 2$).
3. Verificar el cumplimiento estricto de las instrucciones obligatorias (cargas y almacenamientos de $8\text{ bits}$ parte baja/alta y $16\text{ bits}$, control de flujo, `TRAP`) y confirmar que no se viola ninguna prohibición de instrucciones matemáticas complejas por hardware.
4. Justificar qué nuevas instrucciones primitivas se incorporan (ej. `MUL`, `SHL`, `SHR`, `ASR`, `SUB`, `CMP`, `MOV`, etc.) y cuánto reducirán el conteo de instrucciones en los bucles críticos del benchmark.
5. Documentar esta especificación en un archivo `ISA_SPEC.md`.

**Entregable y Punto de Control (STOP):**
* Presenta el archivo `ISA_SPEC.md` con la tabla completa de instrucciones y formatos de bits.
* **DETENTE y espera aprobación del diseño de la ISA antes de programar el ensamblador.**

---

### FASE 2: Desarrollo y Validación del Ensamblador y Enlazador (`assembler`)
**Objetivo:** Construir el ensamblador de dos pasadas capaz de traducir múltiples módulos `.asm` de la nueva ISA a un único ejecutable en código máquina alineado a bytes pares.

**Tareas:**
1. Implementar el analizador léxico/sintáctico para todos los mnemónicos definidos en `ISA_SPEC.md` y directivas (`.ORIG`, `.END`, `.FILL`, `.BLKW`, `.STRINGZ`, `.BYTE`, `.EXTERNAL`).
2. Implementar la **resolución de símbolos inter-módulo (`.EXTERNAL`)** para unificar el programa principal de la calculadora con todas las subrutinas del benchmark.
3. Implementar la **gestión de memoria *byte-addressable* y alineación**:
   * Incrementar el *Location Counter* en $+2$ por cada instrucción y $+2$ por cada `.FILL` (o $+1$ por cada `.BYTE` / carácter de `.STRINGZ`).
   * Si tras una directiva de datos el *Location Counter* queda en dirección impar, insertar automáticamente $1\text{ byte}$ de relleno (`0x00`) y reportar el ajuste antes de ensamblar la siguiente instrucción.
   * Calcular correctamente los desplazamientos relativos al $PC$ (`PCoffset`) considerando la escala en bytes.
4. Generar el archivo de salida en formato hexadecimal/binario con los **primeros $2\text{ bytes}$ indicando la dirección `.ORIG`**.
5. Crear un conjunto de pruebas unitarias para verificar codificación de bits, resolución de `.EXTERNAL` y relleno automático por alineación impar.

**Entregable y Punto de Control (STOP):**
* Presenta el código del ensamblador y el resultado de las pruebas unitarias (incluyendo un caso donde datos de longitud impar obliguen a insertar padding de alineación).
* **DETENTE y espera aprobación antes de desarrollar el simulador.**

---

### FASE 3: Desarrollo y Validación del Simulador Funcional (`simulator`)
**Objetivo:** Implementar el núcleo de ejecución separado del ensamblador que interprete el archivo de código máquina y recolecte métricas exactas.

**Tareas:**
1. Implementar el modelo de memoria de $65.536\text{ bytes}$ ($2^{16}$ direcciones direccionables al byte, definiendo claramente el *endianness* consistente con el ensamblador).
2. Implementar el cargador de programas que lea los primeros $2\text{ bytes}$ como dirección de carga inicial y ubique el resto del binario/hexadecimal en memoria.
3. Implementar el ciclo *Fetch-Decode-Execute*:
   * Incremento $PC \leftarrow PC + 2$ en el *Fetch*.
   * Decodificación del opcode de $5\text{ bits}$ (`IR[15:11]`) y ejecución de todas las instrucciones de `ISA_SPEC.md`.
   * **Excepción de alineación:** Verificar en cada salto (`BR`, `JMP`, `JSR`, `JSRR`) que la dirección destino sea par; si es impar, abortar con mensaje de error explícito.
   * Soporte para I/O y `TRAP` (ej. `GETC`, `OUT`, `PUTS`, `IN`, `HALT`, y soporte para modo de ejecución automatizado/batch sin bloqueo interactivo si el benchmark lee parámetros desde memoria).
4. Implementar los contadores de métricas:
   * Total de instrucciones ejecutadas.
   * Total de bytes de memoria utilizados (código + datos estáticos/dinámicos escritos).
5. Validar el simulador ejecutando programas de prueba que ejerciten operaciones de $8\text{ bits}$ (parte alta y baja), $16\text{ bits}$, aritmética con signo y excepciones de alineación.

**Entregable y Punto de Control (STOP):**
* Presenta el código del simulador y la salida de las pruebas de validación (incluyendo la captura de una excepción por salto impar).
* **DETENTE y espera aprobación antes de migrar y optimizar el benchmark completo.**

---

### FASE 4: Migración, Optimización del Benchmark e Informe de Métricas
**Objetivo:** Adaptar y optimizar todos los archivos `.asm` del benchmark para la nueva ISA, ejecutarlos en el simulador y documentar las métricas finales.

**Tareas:**
1. Migrar los archivos `.asm` del benchmark original a la sintaxis y capacidades de la nueva ISA:
   * Adaptar desplazamientos de memoria de palabras a bytes (ej. arreglos/tablas `LUT` de $16\text{ bits}$ ahora avanzan de a $+2$ bytes).
   * Reemplazar rutinas lentas (como multiplicaciones por sumas sucesivas o corrimientos bit a bit mediante sumas) por las nuevas instrucciones primitivas diseñadas en la Fase 1, **manteniendo intacta la precisión en punto fijo ($Q_{m.n}$)**.
2. Ensamblar todo el benchmark unificado con el ensamblador de la Fase 2, verificando que no queden símbolos `.EXTERNAL` sin resolver ni errores de alineación.
3. Ejecutar el benchmark completo en el simulador de la Fase 3 para un conjunto representativo de casos de prueba de todas las funciones de la calculadora.
4. Contrastar los resultados obtenidos en punto fijo contra los valores teóricos exactos (en punto flotante de referencia en Python/C) para calcular el error absoluto/relativo y verificar la precisión.
5. Generar un resumen comparativo de métricas (`BENCHMARK_RESULTS.md`) con:
   * Resultados de cada función evaluada.
   * Precisión alcanzada y formato $Q$ utilizado por función.
   * Cantidad de instrucciones ejecutadas (estimación base vs. ISA optimizada).
   * Uso total de memoria en bytes.

**Entregable y Punto de Control Final:**
* Presenta el benchmark migrado funcionando, la tabla completa de resultados y métricas de desempeño, y los comandos exactos para reproducir el ensamblado y la simulación.
```

Con este archivo en la raíz de tu workspace (por ejemplo, guardado como `INSTRUCCIONES_AGENTE_LAB3.md` o referenciado con `@INSTRUCCIONES_AGENTE_LAB3.md` en el chat del agente de VS Code), el asistente quedará configurado con todas las reglas técnicas de los PDFs y obligado a detenerse tras cada hito para que puedas revisar y validar su trabajo antes de avanzar. ¿Deseas ajustar algún detalle de las fases o agregar alguna convención específica de tu grupo?