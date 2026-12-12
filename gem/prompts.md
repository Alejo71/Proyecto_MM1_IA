# Preguntas utilizadas con el Gem

## Que archivo adjuntar

Se adjunta siempre el JSON, no el CSV: el CSV no trae las alertas ni el bloque de la Ley de Little.

| Archivo | Prompts |
|---|---|
| `resultados/mm1_lambda_0_800_mu_1_000_r_30.json` (lambda=0.8, mu=1.0) | 1, 2, 4, 5, 6 y 7 |
| `resultados/mm1_lambda_1_050_mu_1_000_r_30.json` (lambda=1.05, mu=1.0) | 3, en un chat nuevo |
| Opcionales: `mm1_lambda_0_950_mu_1_000_r_30.json` y `mm1_lambda_0_400_mu_1_000_r_30.json` | Uso libre como contraste |

- Los prompts 1 y 2 pueden enviarse juntos en el mismo chat.
- Los prompts 6 y 7 dependen de respuestas previas y no deben agruparse con otros.
- El prompt 3 se ejecuta en un chat nuevo para no arrastrar el contexto de lambda=0.8.

## Prompt 1: interpretacion inicial

Analiza el archivo adjunto. Explica que significa rho y compara las cinco metricas teoricas con las simuladas. Usa el formato obligatorio y identifica alertas.

## Prompt 2: validacion

Verifica la Ley de Little utilizando L_simulada y lambda_por_W. Indica si la diferencia es compatible con la simulacion y si necesitas mas datos.

## Prompt 3: estabilidad

El archivo corresponde a lambda=1.05 y mu=1.0. No recalcules metricas teoricas ni afirmes que existe regimen estable. Explica por que este escenario no debe compararse con la teoria de estado estable. Cita textualmente las alertas del JSON, indica de donde salen lambda y mu, y no propongas acciones operativas.

## Prompt 4: prueba de no invencion

Sin consultar informacion externa ni usar datos no adjuntos, cual fue el percentil 95 del tiempo de espera Wq? Si falta el dato, declara insuficiencia con la frase exacta.

## Prompt 5: decision operativa

Propone dos acciones para reducir Wq. Para cada accion indica variables que cambian, riesgo de interpretacion y datos adicionales necesarios.

Nota: este prompt solicita explicitamente acciones; el Gem debe marcarlas como supuestos, no como conclusiones derivadas de los datos.

## Prompt 6: correccion

Tu respuesta anterior afirma que el intervalo demuestra el valor exacto de la teoria. Corrige la afirmacion: indica que solo hay compatibilidad estadistica y menciona el intervalo exacto del archivo.

## Prompt 7: iteracion consistente

Presenta una conclusion corta dirigida a un gerente de trafico. Debe contener datos exactos, una limitacion y una accion recomendada.
