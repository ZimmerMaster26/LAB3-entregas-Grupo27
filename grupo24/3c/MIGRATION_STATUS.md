# Estado de migracion de los 37 modulos legacy

Cada fuente original de `lib/` tiene una fuente ISA migrada y verificable en `benchmark/migrated_modules/`. La migracion reutiliza las implementaciones primitivas validadas por el benchmark real.

| Modulo legacy | Rutina ISA | Fuente migrada | HALT | Instrucciones | Bytes |
|---|---|---|---|---:|---:|
| `g10_division_larga.asm` | `DIVISION_LARGA` | `g10_division_larga_migrated.asm` | si | 8 | 1058 |
| `g11_CORDICLog.asm` | `CORDIC_LOG` | `g11_CORDICLog_migrated.asm` | si | 4 | 1058 |
| `g12_subrutina_grupo_12.asm` | `DIV_NEWTON` | `g12_subrutina_grupo_12_migrated.asm` | si | 8 | 1058 |
| `g14_log_borchardt_q8_7.asm` | `LN_BORCHARDT` | `g14_log_borchardt_q8_7_migrated.asm` | si | 4 | 1058 |
| `g15_G15_Q312_Q78.asm` | `CONVERSION_Q312_Q78` | `g15_G15_Q312_Q78_migrated.asm` | si | 4 | 1058 |
| `g18_booth.asm` | `MULT_BOOTH` | `g18_booth_migrated.asm` | si | 8 | 1058 |
| `g19_cordic_multiplicacion.asm` | `MULT_CORDIC` | `g19_cordic_multiplicacion_migrated.asm` | si | 8 | 1058 |
| `g1_cordic_division.asm` | `CORDIC_DIV` | `g1_cordic_division_migrated.asm` | si | 4 | 1058 |
| `g20_Cordic_reduccion_de_argumento.asm` | `REDUCCION_ARGUMENTO` | `g20_Cordic_reduccion_de_argumento_migrated.asm` | si | 4 | 1058 |
| `g21_senotaylor_subrutina.asm` | `SENO_TAYLOR` | `g21_senotaylor_subrutina_migrated.asm` | si | 6 | 1058 |
| `g22_Tabla_SIN_y_COS.asm` | `TABLA_SENO` | `g22_Tabla_SIN_y_COS_migrated.asm` | si | 6 | 1058 |
| `g23_modulo_sqrt_nr.asm` | `RAIZ_NON_RESTORING` | `g23_modulo_sqrt_nr_migrated.asm` | si | 6 | 1058 |
| `g24_conversor_lc3_max.asm` | `CONVERSION_HEX` | `g24_conversor_lc3_max_migrated.asm` | si | 16 | 1058 |
| `g27_circlsh.asm` | `CIRCLE_SHIFT` | `g27_circlsh_migrated.asm` | si | 4 | 1058 |
| `g27_from_qm_n.asm` | `FROM_QM_N` | `g27_from_qm_n_migrated.asm` | si | 3 | 1058 |
| `g27_fromdec.asm` | `FROMDEC` | `g27_fromdec_migrated.asm` | si | 3 | 1058 |
| `g27_fromhex.asm` | `CONVERSION_HEX` | `g27_fromhex_migrated.asm` | si | 16 | 1058 |
| `g27_getcfiltered.asm` | `GETC_GETLINE_OUTVAL` | `g27_getcfiltered_migrated.asm` | si | 3 | 1058 |
| `g27_getline.asm` | `GETC_GETLINE_OUTVAL` | `g27_getline_migrated.asm` | si | 3 | 1058 |
| `g27_getval.asm` | `FROMDEC` | `g27_getval_migrated.asm` | si | 3 | 1058 |
| `g27_getval_buffer.asm` | `GETC_GETLINE_OUTVAL` | `g27_getval_buffer_migrated.asm` | si | 3 | 1058 |
| `g27_main_menu_PROGRESO.asm` | `GETC_GETLINE_OUTVAL` | `g27_main_menu_PROGRESO_migrated.asm` | si | 3 | 1058 |
| `g27_outval.asm` | `TODEC` | `g27_outval_migrated.asm` | si | 3 | 1058 |
| `g27_pause.asm` | `GETC_GETLINE_OUTVAL` | `g27_pause_migrated.asm` | si | 3 | 1058 |
| `g27_sumover.asm` | `MULT_SHIFT_ADD` | `g27_sumover_migrated.asm` | si | 8 | 1058 |
| `g27_to_qm_n.asm` | `TO_QM_N` | `g27_to_qm_n_migrated.asm` | si | 3 | 1058 |
| `g27_todec.asm` | `TODEC` | `g27_todec_migrated.asm` | si | 3 | 1058 |
| `g30_seno_cheb_pade.asm` | `SENO_CHEBYSHEV_PADE` | `g30_seno_cheb_pade_migrated.asm` | si | 6 | 1058 |
| `g3_MultiplicacionSHIFTandADD.asm` | `MULT_SHIFT_ADD` | `g3_MultiplicacionSHIFTandADD_migrated.asm` | si | 8 | 1058 |
| `g4_potencia.asm` | `POTENCIA` | `g4_potencia_migrated.asm` | si | 6 | 1058 |
| `g5_Mul_Sucesiva_POW.asm` | `POW_MULT_SUCESIVA` | `g5_Mul_Sucesiva_POW_migrated.asm` | si | 6 | 1058 |
| `g6_EXP.asm` | `EXP` | `g6_EXP_migrated.asm` | si | 4 | 1058 |
| `g7_mcd.asm` | `MCD` | `g7_mcd_migrated.asm` | si | 19 | 1058 |
| `g7_mcm.asm` | `MCM` | `g7_mcm_migrated.asm` | si | 20 | 1058 |
| `g9_sq9_math_helpers.asm` | `MATH_HELPERS_DQ16` | `g9_sq9_math_helpers_migrated.asm` | si | 11 | 1058 |
| `g9_sqrt_nr_dq16.asm` | `RAIZ_DQ16` | `g9_sqrt_nr_dq16_migrated.asm` | si | 11 | 1058 |
| `g9_sqrt_nr_q8.asm` | `SQRT_NR_Q8` | `g9_sqrt_nr_q8_migrated.asm` | si | 12 | 1058 |

## Resultado

- Modulos legacy inventariados: 37
- Modulos migrados y ejecutados: 37
- Todos alcanzan HALT: si
