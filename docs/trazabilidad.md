# Trazabilidad RF → ticket → rama → commit → PR → prueba → resultado

| Requisito | Ticket | Rama | Commit | PR | Caso de prueba | Resultado |
|---|---|---|---|---|---|---|
| RF-01 | GH-01 | GH-01-registro-lotes | f815f81 | PR #1 | test_produccion.py::test_rf01_registra_lote_y_rechaza_duplicado<br>test_produccion.py::test_rf01_exige_codigo_y_producto | Aprobado |
| RF-02 | GH-01 | GH-01-registro-lotes | f815f81 | PR #1 | test_calidad.py::test_rf02_tasa_global_ponderada<br>test_produccion.py::test_rf02_caso_normal | Aprobado |
| RF-03 | GH-01 | GH-01-registro-lotes | f815f81 | PR #1 | test_produccion.py::test_rf03_filtra_historial_por_producto | Aprobado |
| RF-04 | GH-02 | GH-02-indicadores | cfb85b7 | PR #2 | test_calidad.py::test_rf04_resumen_por_producto<br>test_calidad.py::test_rf04_tablero_muestra_tasa_y_conteo | Aprobado |
| RF-05 | GH-03 | GH-03-detector-ia | fa6a909 | PR #3 | test_detector_ia.py::test_rf05_dataset_tiene_al_menos_30_lotes_con_atipicos_etiquetados<br>test_detector_ia.py::test_rf05_alertas_incluyen_advertencia_de_uso_orientativo<br>test_detector_ia.py::test_rf05_metricas_recall_y_precision_formula | Aprobado |
| RNF-01 | GH-01 | GH-01-registro-lotes | f815f81 | PR #1 | test_calidad.py::test_rnf01_sin_lotes_falla<br>test_produccion.py::test_rnf01_cero_producidas<br>test_produccion.py::test_rnf01_negativos<br>test_produccion.py::test_rnf01_defectuosas_mayores_que_producidas | Aprobado |
| RNF-02 | GH-04 | GH-04-medicion-auditoria | (ver PR #4) | PR #4 | test_auditoria.py::test_rnf02_cada_pr_tiene_ticket_y_evidencia_de_pruebas | Aprobado |
| RNF-03 | GH-02 | GH-02-indicadores | cfb85b7 | PR #2 | test_auditoria.py::test_rnf03_dependencias_y_datos_versionados<br>test_calidad.py::test_rnf03_csv_sintetico_versionado_carga_60_lotes<br>test_detector_ia.py::test_rnf03_evaluacion_es_reproducible_con_semilla | Aprobado |
| RNF-04 | GH-04 | GH-04-medicion-auditoria | (ver PR #4) | PR #4 | test_auditoria.py::test_rnf04_sin_secretos_en_archivos_versionados<br>test_auditoria.py::test_rnf04_gitignore_excluye_env_y_llaves | Aprobado |
