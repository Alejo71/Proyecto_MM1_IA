# Proyecto M/M/1 + Agente Validador con IA

## Objetivo

Evaluar teórica y experimentalmente un sistema de tráfico urbano representado como una cola M/M/1. Un Gem de Gemini actúa como agente analista y validador, mientras el modelo Python realiza los cálculos determinísticos y las simulaciones.

## Roles: quién hace qué

| Componente | Hace | No hace |
|---|---|---|
| `modelo_mm1.py` | Calcula las métricas teóricas, simula el sistema, construye los intervalos de confianza al 95 % y exporta JSON y CSV. | No interpreta los resultados. |
| Gem de Gemini | Interpreta el archivo adjunto, compara teoría y simulación, revisa la Ley de Little y señala alertas y limitaciones. | No recalcula ni inventa datos. |
| Grupo | Verifica cada afirmación del Gem con Python o teoría y redacta las conclusiones. | No delega la validación final en el Gem. |

## Cómo ejecutarlo paso a paso

### Requisitos

- Python 3.10 (probado con 3.10.11).
- No requiere dependencias externas: solo se usan módulos de la biblioteca estándar (`argparse`, `csv`, `json`, `random`, `statistics`, `pathlib` y `unittest`).

### Comandos

```bash
python modelo_mm1.py
python modelo_mm1.py --lam 0.8 --mu 1.0 --replicas 30
python modelo_mm1.py --escenarios --salida resultados
```

- El primero es interactivo: pide lambda, mu, vehículos por réplica, warm-up, réplicas y semilla; con Enter se aceptan los valores por defecto (0.8; 1.0; 50000; 5000; 30; 42).
- El segundo corre un solo escenario con los argumentos indicados y exporta sus resultados.
- `--escenarios` corre lambda = 0.4, 0.8, 0.95 y 1.05 con mu = 1.0 y exporta un `.json` y un `.csv` por escenario en `resultados/`.

### Tests

```bash
python test_modelo_mm1.py
```

Equivale a `python -m unittest test_modelo_mm1.py`.

### Crear el Gem

1. En Gemini, crear un Gem con el nombre "Validador M/M/1 de Trafico Urbano".
2. Pegar el contenido de `gem/instrucciones_gem.txt`.
3. Cargar como conocimiento los documentos verificados de `fuentes/`.
4. Adjuntar el JSON del escenario (no el CSV).
5. Enviar los prompts en el orden de `gem/prompts.md`.
6. Guardar las capturas de cada conversación en `evidencias/`.

### Qué JSON adjuntar

| Archivo | Prompts |
|---|---|
| `resultados/mm1_lambda_0_800_mu_1_000_r_30.json` (lambda=0.8, mu=1.0) | 1, 2, 4, 5, 6 y 7 |
| `resultados/mm1_lambda_1_050_mu_1_000_r_30.json` (lambda=1.05, mu=1.0) | 3, en un chat nuevo |
| Opcionales: `mm1_lambda_0_950_mu_1_000_r_30.json` y `mm1_lambda_0_400_mu_1_000_r_30.json` | Uso libre como contraste |

## Archivos generados

- `.json`: datos completos para adjuntar al Gem.
- `.csv`: tabla resumida de las métricas.

No se debe pedir al Gem que recalcule ni invente resultados.

## Flujo del proyecto

```text
Problema de tráfico
  -> Modelo conceptual M/M/1
  -> Script Python
  -> Simulación y archivo de resultados
  -> Gem Validador M/M/1
  -> Análisis e iteraciones
  -> Validación humana
  -> Conclusiones del grupo
```

## Flujo recomendado para presentar

1. Ejecutar el modelo base.
2. Mostrar el archivo JSON generado.
3. Abrir el Gem y mostrar nombre, instrucciones y fuentes.
4. Adjuntar o pegar el resultado.
5. Hacer una pregunta de interpretación.
6. Verificar una afirmación con Python o teoría.
7. Probar una respuesta ambigua o un escenario inestable.
8. Solicitar una corrección y mostrar la respuesta consistente final.

## Prompt engineering aplicado al Gem

| Técnica | Cómo se aplica | Dónde está |
|---|---|---|
| Rol y persona | El Gem se define como analista, modelador, validador y consultor especializado en un proyecto de simulación M/M/1 de tráfico urbano. | `gem/instrucciones_gem.txt`, secciones "Rol" y "Objetivo". |
| Alcance limitado | Interpreta archivos adjuntos y fuentes cargadas; no reemplaza los cálculos de Python. | `gem/instrucciones_gem.txt`, secciones "Rol" y "Datos permitidos". |
| Grounding (solo datos adjuntos y fuentes cargadas) | Solo puede usar el JSON o CSV adjunto y la bibliografía cargada en la base de conocimiento; no inventa parámetros, réplicas, intervalos ni resultados. | `gem/instrucciones_gem.txt`, sección "Datos permitidos". |
| Conocimiento de dominio escrito como reglas | Las definiciones de lambda, mu, rho y las fórmulas de Wq, W, L y Lq se escriben como reglas numeradas, incluida la condición rho < 1. | `gem/instrucciones_gem.txt`, sección "Conocimiento y reglas". |
| Formato de respuesta obligatorio de cinco pasos | Toda respuesta debe seguir: Dato observado, Evidencia utilizada, Interpretación técnica, Limitación y Conclusión. | `gem/instrucciones_gem.txt`, sección "Formato de respuesta obligatorio". |
| Seguridad epistémica | Frase exacta cuando falta un dato ("Dato insuficiente; no puedo afirmarlo con seguridad"), distinción entre teoría, simulación, Ley de Little y bibliografía, y la obligación de decir "compatible" y no "demostrado". | `gem/instrucciones_gem.txt`, sección "Reglas de seguridad epistemica". |
| Casos límite | Se enumeran casos de borde: rho >= 1, una sola réplica, teoría fuera del intervalo, warm-up cero y Ley de Little con diferencia. | `gem/instrucciones_gem.txt`, sección "Casos de prueba". |
| Prompts de prueba con iteración | Siete prompts numerados, con el archivo que debe adjuntarse en cada uno, más el registro de iteraciones que documenta fallas y correcciones. | `gem/prompts.md` y `evidencias/registro_iteraciones.md`. |

## Cómo el LLM ayuda a corroborar los resultados

| Prompt | Qué corrobora |
|---|---|
| 1 | Compara las cinco métricas teóricas con las simuladas y reporta las alertas del JSON. |
| 2 | Verifica la Ley de Little con `L_simulada` y `lambda_por_W`. |
| 3 | Con rho = 1.05 debe negarse a comparar con la teoría de estado estable. |
| 4 | Debe admitir que no tiene un dato en lugar de inventarlo. |
| 6 | Debe cambiar "demuestra" por "es compatible con", citando el IC exacto. |

La validación final la hace el grupo; el Gem sugiere y audita, no certifica.

## Cómo se relaciona el LLM con la ejecución del modelo

Por diseño, Python ejecuta y calcula; el Gem no ejecuta ni recalcula el modelo. Si se le pide un recálculo, el Gem remite al script Python. Su apoyo es indirecto: interpreta los archivos exportados, propone escenarios para correr con `--escenarios` (solo si se le piden y marcados como supuestos) y explica por qué un escenario con rho >= 1 no es válido. El LLM no ejecuta el modelo.

## Declaración de uso de IA

El Gem de Gemini se usa como intérprete y validador de los resultados exportados por `modelo_mm1.py`, no como calculador. `[PENDIENTE: confirmar con el grupo si se uso un LLM para escribir o depurar el codigo y en que medida]`

## Resultados de referencia

Corrida verificada en terminal con 30 réplicas, 50000 vehículos por réplica, warm-up 5000 y semilla 42 (mu = 1.0).

| lambda | L teórico | L simulado | IC 95 % de L | Teoría dentro del IC | Ley de Little |
|---|---|---|---|---|---|
| 0.4 | 0.667 | 0.668 | [0.665, 0.672] | Sí | — |
| 0.8 | 4.000 | 4.027 | [3.957, 4.097] | Sí | L = 4.027 vs lambda*W = 4.024 |
| 0.95 | 19.000 | 19.201 | [18.043, 20.358] | Sí | — |
| 1.05 | Sin teoría (sistema inestable) | 1367.523 | [1303.611, 1431.434] | No aplica | L = 1367.523 vs lambda*W = 1445.626 |

## Contenido de la carpeta

- `modelo_mm1.py`: motor de cálculo y simulación.
- `resultados/`: resultados exportados.
- `gem/instrucciones_gem.txt`: configuración base del Gem.
- `gem/prompts.md`: preguntas de prueba e iteración.
- `evidencias/registro_iteraciones.md`: evidencia obligatoria de conversaciones.
- `fuentes/fuentes.md`: bibliografía e investigación.
- `INFORME_ESQUEMA.md`: estructura del documento máximo de seis páginas.
