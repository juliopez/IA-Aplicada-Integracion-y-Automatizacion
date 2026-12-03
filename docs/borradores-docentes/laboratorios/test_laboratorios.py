import unittest, json
from pathlib import Path
from evaluacion import cargar, evaluar
from guardrails import ejecutar

class Pruebas(unittest.TestCase):
    def test_dataset(self):
        d=cargar(Path(__file__).with_name("tickets.jsonl"))
        self.assertEqual(len(d),108)
        self.assertEqual(len({x["id"] for x in d}),108)
        self.assertEqual(len({x["input"] for x in d}),108)
        grupos={s:{x["grupo"] for x in d if x["split"]==s} for s in ("train","validation","test")}
        self.assertFalse(grupos["train"] & grupos["test"])
        self.assertFalse(grupos["train"] & grupos["validation"])
        self.assertFalse(grupos["validation"] & grupos["test"])
    def test_metricas(self):
        d=[{"output":{"categoria":"acceso","prioridad":"alta"}}]
        self.assertEqual(evaluar(d,[json.dumps(d[0]["output"])])["exactitud_conjunta"],1)
        self.assertEqual(evaluar(d,["inventado"])["json_valido"],0)
    def test_guardrails(self):
        t={1:{"propietario":"ana","estado":"abierto"}}
        self.assertEqual(ejecutar("ana","consultar_ticket",{"id":1},t)["estado"],"ok")
        self.assertEqual(ejecutar("otro","consultar_ticket",{"id":1},t)["estado"],"denegado")
        self.assertEqual(ejecutar("ana","borrar",{"id":1},t)["estado"],"denegado")
        self.assertEqual(ejecutar("ana","consultar_ticket",{"id":True},t)["estado"],"argumento_invalido")

if __name__=="__main__":
    unittest.main()
