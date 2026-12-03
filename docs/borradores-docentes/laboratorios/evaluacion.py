import json
from collections import Counter
from pathlib import Path

def cargar(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]

def evaluar(casos, predicciones):
    if len(casos) != len(predicciones):
        raise ValueError("Cantidad de predicciones incorrecta")
    n = len(casos)
    if not n:
        raise ValueError("Sin casos")
    validos = aciertos = cat = pri = 0
    matriz = Counter()
    for caso, raw in zip(casos, predicciones):
        real = caso["output"]
        try:
            p = json.loads(raw)
            assert isinstance(p, dict) and set(p) == {"categoria", "prioridad"}
            assert p["categoria"] in {"acceso", "servicio", "otro"}
            assert p["prioridad"] in {"baja", "media", "alta"}
            validos += 1
        except (ValueError, TypeError, AssertionError):
            p = {"categoria": "INVALIDO", "prioridad": "INVALIDO"}
        cat += p["categoria"] == real["categoria"]
        pri += p["prioridad"] == real["prioridad"]
        aciertos += p == real
        matriz[(real["categoria"], p["categoria"])] += 1
    f1 = []
    for c in ("acceso", "servicio", "otro"):
        tp = matriz[c,c]
        fp = sum(v for (a,b),v in matriz.items() if b==c and a!=c)
        fn = sum(v for (a,b),v in matriz.items() if a==c and b!=c)
        f1.append(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
    return {"n":n,"json_valido":validos/n,"exactitud_conjunta":aciertos/n,
            "categoria":cat/n,"prioridad":pri/n,"macro_f1_categoria":sum(f1)/3}

if __name__ == "__main__":
    import sys
    casos = [x for x in cargar(sys.argv[1]) if x["split"] == "test"]
    pred = cargar(sys.argv[2])
    if [x["id"] for x in pred] != [x["id"] for x in casos]:
        raise ValueError("IDs u orden no coinciden")
    print(json.dumps(evaluar(casos,[x["respuesta"] for x in pred]),indent=2))
