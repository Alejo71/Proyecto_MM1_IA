# Proyecto M/M/1 + Agente Validador con IA

## Objetivo

Evaluar teórica y experimentalmente un sistema de tráfico urbano representado como una cola M/M/1. Un Gem de Gemini actúa como agente analista y validador, mientras el modelo Python realiza los cálculos determinísticos y las simulaciones.

## Ejecutar

```bash
python modelo_mm1.py
python modelo_mm1.py --lam 0.8 --mu 1.0 --replicas 30
python modelo_mm1.py --escenarios --salida resultados
```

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

## Contenido de la carpeta

- `modelo_mm1.py`: motor de cálculo y simulación.
- `resultados/`: resultados exportados.
- `gem/instrucciones_gem.txt`: configuración base del Gem.
- `gem/prompts.md`: preguntas de prueba e iteración.
- `evidencias/registro_iteraciones.md`: evidencia obligatoria de conversaciones.
- `fuentes/fuentes.md`: bibliografía e investigación.
- `INFORME_ESQUEMA.md`: estructura del documento máximo de seis páginas.
