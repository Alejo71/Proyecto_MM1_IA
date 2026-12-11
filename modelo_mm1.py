"""Modelo M/M/1 de trafico urbano con resultados exportables para validacion por IA."""

import argparse
import csv
import json
import random
import statistics
from pathlib import Path

DEFECTOS = {
    "lam": 0.8,
    "mu": 1.0,
    "vehiculos": 50000,
    "warmup": 5000,
    "replicas": 30,
    "semilla": 42,
}

T_CRIT = {
    1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
    6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
    11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
    16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086,
    21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060,
    26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042,
}


def t_critico(grados_libertad):
    if grados_libertad in T_CRIT:
        return T_CRIT[grados_libertad]
    return 2.0 if grados_libertad <= 60 else 1.96


def pedir(texto, tipo, defecto, minimo):
    while True:
        crudo = input(f"{texto} [{defecto}]: ").strip()
        if crudo == "":
            return defecto
        try:
            valor = tipo(crudo)
        except ValueError:
            print("  Valor no valido, intenta de nuevo.")
            continue
        if valor < minimo:
            print(f"  Debe ser >= {minimo}.")
            continue
        return valor


def leer_parametros():
    parser = argparse.ArgumentParser(description="Simulacion M/M/1 de trafico urbano")
    parser.add_argument("--lam", type=float)
    parser.add_argument("--mu", type=float)
    parser.add_argument("--vehiculos", type=int)
    parser.add_argument("--warmup", type=int)
    parser.add_argument("--replicas", type=int)
    parser.add_argument("--semilla", type=int)
    parser.add_argument("--escenarios", action="store_true",
                        help="Ejecuta baja carga, diseno, saturacion e inestable")
    parser.add_argument("--salida", default="resultados",
                        help="Directorio para exportar archivos")
    args = parser.parse_args()

    if args.escenarios:
        return args

    parametros_proporcionados = (
        args.lam is not None
        or args.mu is not None
        or args.vehiculos is not None
        or args.warmup is not None
        or args.replicas is not None
        or args.semilla is not None
    )
    if parametros_proporcionados:
        parametros = {
            clave: getattr(args, clave) if getattr(args, clave) is not None else defecto
            for clave, defecto in DEFECTOS.items()
        }
    else:
        print("=== Parametros (Enter = valor por defecto) ===")
        parametros = {
            "lam": pedir("Tasa de llegadas lambda (veh/min)", float, DEFECTOS["lam"], 1e-9),
            "mu": pedir("Tasa de servicio mu (veh/min)", float, DEFECTOS["mu"], 1e-9),
            "vehiculos": pedir("Vehiculos por replica", int, DEFECTOS["vehiculos"], 10),
            "warmup": pedir("Warm-up (vehiculos descartados)", int, DEFECTOS["warmup"], 0),
            "replicas": pedir("Numero de replicas", int, DEFECTOS["replicas"], 1),
            "semilla": pedir("Semilla aleatoria", int, DEFECTOS["semilla"], 0),
        }
    return args, parametros


def validar(parametros):
    if parametros["lam"] <= 0 or parametros["mu"] <= 0:
        raise SystemExit("Error: lambda y mu deben ser positivos.")
    if parametros["warmup"] >= parametros["vehiculos"]:
        raise SystemExit("Error: warm-up debe ser menor que vehiculos.")
    if parametros["replicas"] < 1:
        raise SystemExit("Error: se necesita al menos 1 replica.")


def teoria_mm1(lam, mu):
    if lam >= mu:
        return None
    rho = lam / mu
    return {
        "rho": rho,
        "L": rho / (1 - rho),
        "Lq": rho ** 2 / (1 - rho),
        "W": 1 / (mu - lam),
        "Wq": rho / (mu - lam),
    }


def simular_replica(lam, mu, vehiculos, warmup, rng):
    llegada = 0.0
    llegadas = []
    servicios = []

    for _ in range(vehiculos):
        llegada += rng.expovariate(lam)
        llegadas.append(llegada)
        servicios.append(rng.expovariate(mu))

    salida_prev = 0.0
    salidas = []
    esperas = []

    for llegada_vehiculo, servicio in zip(llegadas, servicios):
        inicio = max(llegada_vehiculo, salida_prev)
        esperas.append(inicio - llegada_vehiculo)
        salida_prev = inicio + servicio
        salidas.append(salida_prev)

    wq = statistics.fmean(esperas[warmup:])
    w = statistics.fmean([
        salida - llegada
        for salida, llegada in zip(salidas[warmup:], llegadas[warmup:])
    ])

    t0 = llegadas[warmup]
    t_fin = salidas[-1]
    eventos = [(t, 1) for t in llegadas[warmup:]]
    eventos.extend((t, -1) for t in salidas[warmup:])
    eventos.sort(key=lambda evento: evento[0])

    en_sistema = 0
    t_prev = t0
    area_l = area_lq = area_busy = 0.0

    for tiempo, delta in eventos:
        dt = tiempo - t_prev
        area_l += en_sistema * dt
        area_lq += max(en_sistema - 1, 0) * dt
        area_busy += (1 if en_sistema > 0 else 0) * dt
        en_sistema += delta
        t_prev = tiempo

    duracion = t_fin - t0
    return {
        "Wq": wq,
        "W": w,
        "L": area_l / duracion,
        "Lq": area_lq / duracion,
        "rho": area_busy / duracion,
    }


def resumen(valores):
    media = statistics.fmean(valores)
    if len(valores) < 2:
        return {"media": media, "li": None, "ls": None}
    desviacion = statistics.stdev(valores)
    mitad = t_critico(len(valores) - 1) * desviacion / len(valores) ** 0.5
    return {"media": media, "li": media - mitad, "ls": media + mitad}


def ejecutar(parametros):
    validar(parametros)
    teoria = teoria_mm1(parametros["lam"], parametros["mu"])
    rng = random.Random(parametros["semilla"])
    replicas = [
        simular_replica(
            parametros["lam"], parametros["mu"], parametros["vehiculos"],
            parametros["warmup"], rng,
        )
        for _ in range(parametros["replicas"])
    ]

    simulacion = {}
    comparaciones = {}
    for metricas in ("rho", "L", "Lq", "W", "Wq"):
        resumen_metrica = resumen([replica[metricas] for replica in replicas])
        simulacion[metricas] = resumen_metrica
        if teoria is not None:
            teórico = teoria[metricas]
            dentro = (
                resumen_metrica["li"] is not None
                and resumen_metrica["li"] <= teórico <= resumen_metrica["ls"]
            )
            comparaciones[metricas] = {
                "teoria": teórico,
                "teoria_dentro_ic95": dentro,
            }
        else:
            comparaciones[metricas] = {
                "teoria": None,
                "teoria_dentro_ic95": None,
            }

    ley_little = {
        "L_simulada": simulacion["L"]["media"],
        "lambda_por_W": parametros["lam"] * simulacion["W"]["media"],
    }
    ley_little["diferencia_absoluta"] = abs(
        ley_little["L_simulada"] - ley_little["lambda_por_W"]
    )

    advertencias = []
    if teoria is None:
        advertencias.append("rho >= 1: el sistema es inestable y no existe regimen estable teorico.")
    if parametros["replicas"] < 10:
        advertencias.append("Pocas replicas: intervalos de confianza potencialmente amplios.")
    if parametros["warmup"] == 0:
        advertencias.append("Warm-up igual a cero: posible sesgo por arranque vacio.")
    if parametros["vehiculos"] - parametros["warmup"] < 5000:
        advertencias.append("Muestra corta: puede no alcanzarse el estado estable.")

    return {
        "modelo": "M/M/1",
        "parametros": parametros,
        "teoria": teoria,
        "simulacion": simulacion,
        "comparaciones": comparaciones,
        "ley_little": ley_little,
        "advertencias": advertencias,
        "unidades": {
            "lam": "vehiculos/minuto",
            "mu": "vehiculos/minuto",
            "W": "minutos",
            "Wq": "minutos",
        },
    }


def imprimir_resultado(resultado):
    parametros = resultado["parametros"]
    rho = parametros["lam"] / parametros["mu"]
    print(f"\nM/M/1 lambda={parametros['lam']} mu={parametros['mu']} rho={rho:.3f}")
    print(f"{parametros['replicas']} replicas x {parametros['vehiculos']} vehiculos")

    if resultado["teoria"] is None:
        print("\nADVERTENCIA: sistema inestable; no existen valores teoricos de regimen estable.")
    for advertencia in resultado["advertencias"]:
        print(f"ADVERTENCIA: {advertencia}")

    print(f"\n{'Metrica':<8}{'Teoria':>10}{'Simulado':>11}{'LI95':>11}{'LS95':>11}{'Teoria en IC':>16}")
    for nombre in ("rho", "L", "Lq", "W", "Wq"):
        simulacion = resultado["simulacion"][nombre]
        comparacion = resultado["comparaciones"][nombre]
        teoria = "n/a" if comparacion["teoria"] is None else f"{comparacion['teoria']:.3f}"
        dentro = "-" if comparacion["teoria_dentro_ic95"] is None else (
            "si" if comparacion["teoria_dentro_ic95"] else "NO"
        )
        li = "n/a" if simulacion["li"] is None else f"{simulacion['li']:.3f}"
        ls = "n/a" if simulacion["ls"] is None else f"{simulacion['ls']:.3f}"
        print(f"{nombre:<8}{teoria:>10}{simulacion['media']:>11.3f}{li:>11}{ls:>11}{dentro:>16}")

    little = resultado["ley_little"]
    print(f"\nLey de Little: L={little['L_simulada']:.3f} vs lambda*W={little['lambda_por_W']:.3f}")


def exportar(resultado, directorio):
    destino = Path(directorio)
    destino.mkdir(parents=True, exist_ok=True)
    nombre = (
        f"mm1_lambda_{resultado['parametros']['lam']:.3f}_"
        f"mu_{resultado['parametros']['mu']:.3f}_"
        f"r_{resultado['parametros']['replicas']}"
    ).replace(".", "_")

    json_path = destino / f"{nombre}.json"
    csv_path = destino / f"{nombre}.csv"
    json_path.write_text(json.dumps(resultado, indent=2, ensure_ascii=False), encoding="utf-8")

    filas = []
    for nombre_metrica in ("rho", "L", "Lq", "W", "Wq"):
        simulacion = resultado["simulacion"][nombre_metrica]
        comparacion = resultado["comparaciones"][nombre_metrica]
        filas.append({
            "metrica": nombre_metrica,
            "teoria": comparacion["teoria"],
            "simulada_media": simulacion["media"],
            "ic95_li": simulacion["li"],
            "ic95_ls": simulacion["ls"],
            "teoria_dentro_ic95": comparacion["teoria_dentro_ic95"],
        })

    with csv_path.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0].keys()))
        escritor.writeheader()
        escritor.writerows(filas)

    return json_path, csv_path


def ejecutar_escenarios(directorio):
    escenarios = {
        "baja_carga": 0.40,
        "diseno": 0.80,
        "saturacion": 0.95,
        "inestable": 1.05,
    }
    resultados = []
    for nombre, lambda_relativa in escenarios.items():
        parametros = DEFECTOS.copy()
        parametros["lam"] = lambda_relativa
        resultado = ejecutar(parametros)
        resultado["nombre_escenario"] = nombre
        resultado["criterio_clasificacion"] = (
            "estable" if lambda_relativa < 1 else "inestable"
        )
        imprimir_resultado(resultado)
        exportar(resultado, directorio)
        resultados.append(resultado)
    return resultados


def main():
    lectura = leer_parametros()
    if isinstance(lectura, argparse.Namespace):
        args = lectura
        if args.escenarios:
            ejecutar_escenarios(args.salida)
        return

    args, parametros = lectura
    resultado = ejecutar(parametros)
    imprimir_resultado(resultado)
    json_path, csv_path = exportar(resultado, args.salida)
    print(f"\nExportado: {json_path}")
    print(f"Exportado: {csv_path}")


if __name__ == "__main__":
    main()
