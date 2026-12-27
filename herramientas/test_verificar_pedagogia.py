import tempfile
import unittest
from pathlib import Path
from verificar_pedagogia import inspect, modules

class PedagogiaTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.route=self.root/"programacion"/"prueba"
    def put(self, rel, body):
        p=self.route/rel
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body,encoding="utf-8")
        return p
    def test_detecta_inicio_y_repaso_generico(self):
        self.put("capitulos/01-inicio.md","# Inicio\nRecuerda el capítulo anterior.\n- 30 días: plantea un caso nuevo.\n")
        rows,metrics=inspect(self.root)
        self.assertEqual(metrics["capitulos"],1)
        self.assertIn("INTRO",{r[0] for r in rows})
        self.assertIn("REPASO",{r[0] for r in rows})
    def test_repaso_concreto_no_marcado(self):
        self.put("capitulos/01-inicio.md","# Inicio\n- 30 días: una lista tiene 2, 5 y 8; suma y explica por qué.\n")
        rows,_=inspect(self.root)
        self.assertNotIn("REPASO",{r[0] for r in rows})
    def test_modulo_entrada_y_retorno(self):
        self.put("capitulos/01-inicio.md","# Inicio\n[Evaluación](../EVALUACION-ACUMULATIVA.md#tramo-0101)\n")
        p=self.put("EVALUACION-ACUMULATIVA.md","# Evaluación\n## Tramo 01–01\n[Volver](capitulos/01-inicio.md)\n[Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)\n")
        self.assertEqual(list(modules(p))[0][1:3],(1,1))
        rows,metrics=inspect(self.root)
        self.assertEqual(metrics["modulos_enlace_directo"],1)
        self.assertNotIn("RETORNO",{r[0] for r in rows})
    def test_ancla_explicita_anterior_al_titulo(self):
        self.put("capitulos/01-inicio.md","# Inicio\n[Evaluación](../EVALUACION-ACUMULATIVA.md#eval-1)\n")
        self.put("EVALUACION-ACUMULATIVA.md","# Evaluación\n<a id=\"eval-1\"></a>\n\n## Tramo 01–01\n[Volver](capitulos/01-inicio.md)\n")
        _,metrics=inspect(self.root)
        self.assertEqual(metrics["modulos_enlace_directo"],1)
    def test_pista_repetida(self):
        self.put("capitulos/01-inicio.md","# Inicio\n")
        body="<details><summary>Pista 1</summary>Repite exactamente una instrucción.</details>\n"
        self.put("practicas/01-pistas.md",body*3)
        rows,_=inspect(self.root)
        self.assertIn("PISTA",{r[0] for r in rows})
    def test_dependencia_declarada_tardia(self):
        self.put("capitulos/01-inicio.md","# Inicio\n")
        self.put("MATRIZ-CONOCIMIENTOS.csv","concepto,introduccion,explicacion,primera practica\nconcepto X,01,02,01\n")
        rows,_=inspect(self.root)
        self.assertIn("DEPENDENCIAS_ORDEN",{r[0] for r in rows})
    def test_enlace_incompleto_en_barra_de_navegacion(self):
        self.put("capitulos/01-inicio.md","# Inicio\n[Anterior](01-inicio.md) · [04\n")
        rows,_=inspect(self.root)
        self.assertTrue(any("enlace de navegación posiblemente incompleto" in row[3] for row in rows))
    def test_codigo_no_es_indicacion(self):
        self.put("capitulos/01-inicio.md","# Inicio\n```txt\nRecuerda el capítulo anterior.\n```\n")
        rows,_=inspect(self.root)
        self.assertNotIn("INTRO",{r[0] for r in rows})

if __name__=="__main__":
    unittest.main()
