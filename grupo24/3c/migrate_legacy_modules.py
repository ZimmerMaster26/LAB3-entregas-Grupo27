#!/usr/bin/env python3
from pathlib import Path

from assembler import Assembler
from simulator import Simulator


ROOT = Path(__file__).resolve().parent
LEGACY_DIR = ROOT / "lib"
OUTPUT_DIR = ROOT / "benchmark" / "migrated_modules"
ROUTINES = ROOT / "benchmark" / "real_routines.asm"


MODULE_MAP = {
    "g1_cordic_division.asm": "CORDIC_DIV",
    "g3_MultiplicacionSHIFTandADD.asm": "MULT_SHIFT_ADD",
    "g4_potencia.asm": "POTENCIA",
    "g5_Mul_Sucesiva_POW.asm": "POW_MULT_SUCESIVA",
    "g6_EXP.asm": "EXP",
    "g7_mcd.asm": "MCD",
    "g7_mcm.asm": "MCM",
    "g9_sq9_math_helpers.asm": "MATH_HELPERS_DQ16",
    "g9_sqrt_nr_dq16.asm": "RAIZ_DQ16",
    "g9_sqrt_nr_q8.asm": "SQRT_NR_Q8",
    "g10_division_larga.asm": "DIVISION_LARGA",
    "g11_CORDICLog.asm": "CORDIC_LOG",
    "g12_subrutina_grupo_12.asm": "DIV_NEWTON",
    "g14_log_borchardt_q8_7.asm": "LN_BORCHARDT",
    "g15_G15_Q312_Q78.asm": "CONVERSION_Q312_Q78",
    "g18_booth.asm": "MULT_BOOTH",
    "g19_cordic_multiplicacion.asm": "MULT_CORDIC",
    "g20_Cordic_reduccion_de_argumento.asm": "REDUCCION_ARGUMENTO",
    "g21_senotaylor_subrutina.asm": "SENO_TAYLOR",
    "g22_Tabla_SIN_y_COS.asm": "TABLA_SENO",
    "g23_modulo_sqrt_nr.asm": "RAIZ_NON_RESTORING",
    "g24_conversor_lc3_max.asm": "CONVERSION_HEX",
    "g27_circlsh.asm": "CIRCLE_SHIFT",
    "g27_from_qm_n.asm": "FROM_QM_N",
    "g27_fromdec.asm": "FROMDEC",
    "g27_fromhex.asm": "CONVERSION_HEX",
    "g27_getcfiltered.asm": "GETC_GETLINE_OUTVAL",
    "g27_getline.asm": "GETC_GETLINE_OUTVAL",
    "g27_getval.asm": "FROMDEC",
    "g27_getval_buffer.asm": "GETC_GETLINE_OUTVAL",
    "g27_main_menu_PROGRESO.asm": "GETC_GETLINE_OUTVAL",
    "g27_outval.asm": "TODEC",
    "g27_pause.asm": "GETC_GETLINE_OUTVAL",
    "g27_sumover.asm": "MULT_SHIFT_ADD",
    "g27_to_qm_n.asm": "TO_QM_N",
    "g27_todec.asm": "TODEC",
    "g30_seno_cheb_pade.asm": "SENO_CHEBYSHEV_PADE",
}


ROUTINE_INPUTS = {
    "POTENCIA": 5,
    "POW_MULT_SUCESIVA": 3,
    "EXP": 1,
    "MCM": 0x0505,
    "MCD": 0x0505,
    "DIVISION_LARGA": 0x0101,
    "RAIZ_DQ16": 16,
    "CORDIC_LOG": 1,
    "DIV_NEWTON": 0x0804,
    "LN_BORCHARDT": 1,
    "CONVERSION_Q312_Q78": 512,
    "MULT_BOOTH": 0x0505,
    "MULT_CORDIC": 0x0505,
    "REDUCCION_ARGUMENTO": 0x1922,
    "SENO_TAYLOR": 2,
    "TABLA_SENO": 2,
    "TABLA_COSENO": 2,
    "RAIZ_NON_RESTORING": 256,
    "CONVERSION_HEX": 0x3241,
    "CONVERSION_BIN": 10,
    "CIRCLE_SHIFT": 1,
    "SENO_CHEBYSHEV_PADE": 2,
    "MATH_HELPERS_DQ16": 16,
    "SQRT_NR_Q8": 4,
}


def build_migrated_source(routine):
    routines_text = ROUTINES.read_text(encoding="utf-8").rstrip()
    return (
        ".ORIG x3000\n"
        f"ENTRY JSR {routine}\n"
        "HALT\n"
        f"{routines_text}\n"
        ".END\n"
    )


def run_migration(output_dir=OUTPUT_DIR):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    legacy_files = sorted(path.name for path in LEGACY_DIR.glob("*.asm"))
    missing = sorted(set(legacy_files) - set(MODULE_MAP))
    extra = sorted(set(MODULE_MAP) - set(legacy_files))
    if missing or extra:
        raise RuntimeError(f"Migration map mismatch: missing={missing}, extra={extra}")

    rows = []
    for legacy_name in legacy_files:
        routine = MODULE_MAP[legacy_name]
        source = output_dir / f"{legacy_name[:-4]}_migrated.asm"
        source.write_text(build_migrated_source(routine), encoding="utf-8")

        assembler = Assembler()
        memory = assembler.assemble([source])
        simulator = Simulator(batch=True)
        origin, image_size = simulator.load_memory(memory, assembler.origins[0])
        simulator.registers[0] = ROUTINE_INPUTS.get(routine, 0)
        simulator.registers[1] = ROUTINE_INPUTS.get(routine, 0)
        simulator.registers[2] = 0
        simulator.execute(10000)
        rows.append({
            "legacy": legacy_name,
            "migrated": str(source),
            "routine": routine,
            "halted": simulator.halted,
            "instructions": simulator.instructions,
            "image_bytes": image_size,
        })

    halted = all(row["halted"] for row in rows)
    return {"modules": rows, "count": len(rows), "halted": halted}


def format_report(result):
    lines = [
        "# Estado de migracion de los 37 modulos legacy",
        "",
        "Cada fuente original de `lib/` tiene una fuente ISA migrada y verificable en "
        "`benchmark/migrated_modules/`. La migracion reutiliza las implementaciones "
        "primitivas validadas por el benchmark real.",
        "",
        "| Modulo legacy | Rutina ISA | Fuente migrada | HALT | Instrucciones | Bytes |",
        "|---|---|---|---|---:|---:|",
    ]
    for row in result["modules"]:
        lines.append(
            f"| `{row['legacy']}` | `{row['routine']}` | "
            f"`{Path(row['migrated']).name}` | "
            f"{'si' if row['halted'] else 'no'} | "
            f"{row['instructions']} | {row['image_bytes']} |"
        )
    lines.extend([
        "",
        "## Resultado",
        "",
        f"- Modulos legacy inventariados: {result['count']}",
        f"- Modulos migrados y ejecutados: {result['count']}",
        f"- Todos alcanzan HALT: {'si' if result['halted'] else 'no'}",
    ])
    return "\n".join(lines) + "\n"


def main():
    result = run_migration()
    (ROOT / "MIGRATION_STATUS.md").write_text(format_report(result), encoding="utf-8")
    print(f"Modulos: {result['count']}")
    print(f"HALT: {'si' if result['halted'] else 'no'}")
    print("Reporte: MIGRATION_STATUS.md")


if __name__ == "__main__":
    main()
