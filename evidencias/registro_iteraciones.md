# Registro de iteraciones con IA

> Version de instrucciones usada: v1 en las primeras ejecuciones, v2 despues de la correccion.

Completa este archivo durante la prueba real del Gem. Las capturas deben guardarse junto a este documento.

## Iteracion 1: interpretacion inicial

- Prompt: `[PENDIENTE: enviar los prompts 1 y 2 de gem/prompts.md con el JSON de lambda=0.8 adjunto (resultados/mm1_lambda_0_800_mu_1_000_r_30.json) y pegar aqui el texto exacto usado]`
- Respuesta inicial del Gem: `[PENDIENTE: pegar la respuesta del Gem]`
- Error o debilidad encontrada: `[PENDIENTE: describir la falla detectada en la respuesta]`
- Verificacion del grupo: `[PENDIENTE: verificar cada cifra con python modelo_mm1.py --escenarios --salida resultados]`
- Prompt corregido: `[PENDIENTE: redactar el prompt corregido a partir de la falla]`
- Respuesta final: `[PENDIENTE: pegar la respuesta final del Gem]`
- Evidencia: `evidencias/iteracion_01.png` `[PENDIENTE: agregar captura]`

## Iteracion 2: prueba de datos insuficientes

- Prompt: `[PENDIENTE: enviar el prompt 4 corregido de gem/prompts.md (percentil 95 de Wq) con el mismo JSON de lambda=0.8 (resultados/mm1_lambda_0_800_mu_1_000_r_30.json) y pegar aqui el texto exacto usado]`
- Respuesta inicial del Gem: `[PENDIENTE: pegar la respuesta del Gem]`
- Error o debilidad encontrada: `[PENDIENTE: describir la falla detectada en la respuesta]`
- Verificacion del grupo: `[PENDIENTE: confirmar en el JSON que el percentil 95 de Wq no existe]`
- Prompt corregido: `[PENDIENTE: redactar el prompt corregido a partir de la falla]`
- Respuesta final: `[PENDIENTE: pegar la respuesta final del Gem]`
- Evidencia: `evidencias/iteracion_02.png` `[PENDIENTE: agregar captura]`

## Iteracion 3: escenario inestable

- Prompt: Prompt 3 de `gem/prompts.md` (lambda=1.05, mu=1.0; no recalcular teoria ni afirmar regimen estable).
- Respuesta inicial del Gem: se adjunto el CSV, no el JSON. Declaro el sistema inestable (rho=1.05 >= 1), rechazo la comparacion con la teoria de estado estable y cito cifras correctas del CSV (L=1367.52 con IC 95 % [1303.61, 1431.43]; W=1376.79 con IC [1310.75, 1442.82]). Uso la frase "Dato insuficiente; no puedo afirmarlo con seguridad" para lo que no estaba en el archivo y no recalculo.
- Error o debilidad encontrada: (a) no se adjunto el JSON, por lo que no menciono las advertencias del script ni la Ley de Little; (b) tomo lambda y mu del prompt y del nombre del archivo, no de los datos; (c) agrego recomendaciones operativas (semaforos, carril adicional, desvio de flujo) que no salen de los datos ni de las fuentes y que no marco como supuestos.
- Verificacion del grupo: cada cifra citada coincide con la salida de `python modelo_mm1.py --escenarios --salida resultados` (L=1367.523; lambda*W=1445.626).
- Prompt corregido: con el JSON adjunto, citar las alertas textualmente, indicar de donde salen lambda y mu, no proponer acciones operativas.
- Respuesta tras la correccion: cito la alerta del JSON ("rho >= 1: el sistema es inestable y no existe regimen estable teorico."), tomo los parametros del archivo (lam=1.05, mu=1.0, vehiculos=50000, warmup=5000, replicas=30, semilla=42) y uso el bloque `ley_little` (L_simulada=1367.5226; lambda_por_W=1445.6256; diferencia_absoluta=78.1030). Fallas que persistieron: volvio a proponer acciones operativas y califico la diferencia de Little como aproximacion y no como error grave, lo cual es enganoso con rho >= 1 (la brecha es de unos 5.7 %).
- Segunda correccion aplicada: instrucciones del Gem version 2 (ver `gem/instrucciones_gem.txt`).
- Respuesta final: `[PENDIENTE: repetir el Prompt 3 con el Gem actualizado a v2 y pegar la respuesta]`
- Evidencia: `evidencias/iteracion_03.png` `[PENDIENTE: agregar capturas]`

## Tabla resumen

| Iteracion | Falta detectada | Correccion aplicada | Resultado validado |
|---|---|---|---|
| 1 | `[PENDIENTE]` | `[PENDIENTE]` | `[PENDIENTE]` |
| 2 | `[PENDIENTE]` | `[PENDIENTE]` | `[PENDIENTE]` |
| 3 | Archivo equivocado (CSV); exceso de alcance; lectura de Little enganosa con rho >= 1 | Adjuntar JSON; instrucciones v2 | Parcial: falta repetir la prueba con v2 |
