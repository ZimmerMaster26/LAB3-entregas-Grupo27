#!/usr/bin/env python3
import argparse
import contextlib
import io
import sys
from pathlib import Path

from assembler import Assembler, AssemblyError
from simulator import ExecutionError, Simulator


ROOT = Path(__file__).resolve().parent
REFERENCE_TOTAL = 379579
REFERENCE_USER = 357505
REFERENCE_SYSTEM = 22074
SYSTEM_MODULES = {
    "main_grupo27.asm",
    "g27_main_menu_PROGRESO.asm",
    "g27_getcfiltered.asm",
    "g27_fromhex.asm",
    "g27_pause.asm",
    "g27_from_qm_n.asm",
    "g27_getval.asm",
    "g27_outval.asm",
    "g27_circlsh.asm",
    "g27_getval_buffer.asm",
    "g27_getline.asm",
    "g27_fromdec.asm",
    "g27_todec.asm",
    "g27_to_qm_n.asm",
    "g27_sumover.asm",
}


def _system_addresses(assembler):
    addresses = set()
    origins = list(assembler.module_origins.items())
    maximum = max(assembler.code_addresses, default=0) + 2
    for index, (path, origin) in enumerate(origins):
        end = origins[index + 1][1] if index + 1 < len(origins) else maximum
        if path.name in SYSTEM_MODULES:
            addresses.update(address for address in assembler.code_addresses
                             if origin <= address < end)
    return addresses


def run_integrated(source=None, max_instructions=1000000):
    source = Path(source) if source else ROOT / "main_grupo27.asm"
    assembler = Assembler(integrate=True)
    memory = assembler.assemble([source])
    origin = assembler.origins[0]
    system_addresses = _system_addresses(assembler)

    simulator = Simulator(batch=True, legacy_ptr=True,
                          system_addresses=system_addresses,
                          pointer_addresses=assembler.pointer_words)
    simulator.load_memory(memory, origin)
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        simulator.execute(max_instructions)

    total = simulator.instructions
    user = simulator.user_instructions
    system = simulator.system_instructions
    return {
        "source": str(source.relative_to(ROOT) if source.is_relative_to(ROOT) else source),
        "total": total,
        "user": user,
        "system": system,
        "halted": simulator.halted,
        "reference_total": REFERENCE_TOTAL,
        "reference_user": REFERENCE_USER,
        "reference_system": REFERENCE_SYSTEM,
        "saved_total": REFERENCE_TOTAL - total,
        "saved_user": REFERENCE_USER - user,
        "saved_system": REFERENCE_SYSTEM - system,
        "reduction_total": 100.0 * (REFERENCE_TOTAL - total) / REFERENCE_TOTAL,
        "reduction_user": 100.0 * (REFERENCE_USER - user) / REFERENCE_USER,
        "reduction_system": 100.0 * (REFERENCE_SYSTEM - system) / REFERENCE_SYSTEM,
        "output": output.getvalue(),
        "modules": len(assembler.module_order),
        "origin": origin,
        "bytes": len(memory),
    }


def format_report(result):
    return f"""# Benchmark integrado Grupo 27

Fuente: `{result['source']}`
Módulos enlazados: {result['modules']}
Origen: 0x{result['origin']:04X}; imagen: {result['bytes']} bytes

| Métrica | Optimizado | Referencia G8 | Ahorro | Reducción |
|---|---:|---:|---:|---:|
| Instrucciones totales | {result['total']} | {result['reference_total']} | {result['saved_total']} | {result['reduction_total']:.2f}% |
| Instrucciones de usuario | {result['user']} | {result['reference_user']} | {result['saved_user']} | {result['reduction_user']:.2f}% |
| Instrucciones de SO | {result['system']} | {result['reference_system']} | {result['saved_system']} | {result['reduction_system']:.2f}% |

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
{result['output']}```
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description="Benchmark integrado de la calculadora Grupo 27")
    parser.add_argument("source", nargs="?", default=None)
    parser.add_argument("--max-instructions", type=int, default=1000000)
    parser.add_argument("--report", default=str(ROOT / "INTEGRATED_BENCHMARK.md"))
    args = parser.parse_args(argv)
    try:
        result = run_integrated(args.source, args.max_instructions)
    except (AssemblyError, ExecutionError, OSError) as exc:
        print("Error:", exc, file=sys.stderr)
        return 1
    report = format_report(result)
    Path(args.report).write_text(report, encoding="utf-8")
    print("Instrucciones totales:", result["total"])
    print("Instrucciones de usuario:", result["user"])
    print("Instrucciones de SO:", result["system"])
    print("Referencia:", result["reference_total"],
          "(%d usuario + %d SO)" % (result["reference_user"], result["reference_system"]))
    print("Reducción total: %.2f%%" % result["reduction_total"])
    print("Reporte:", args.report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
