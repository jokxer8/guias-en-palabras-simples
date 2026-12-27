"""Pruebas del verificador estructural sobre un repositorio ficticio y desechable."""
import tempfile
import unittest
from pathlib import Path
from verificar_catalogo import check, visible_lines

class VerificadorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.add("README.md", "**1 capítulos en 1 guías.**\n")
        self.add("programacion/prueba/PLAN-MAESTRO.md","[01](capitulos/01-ejemplo.md)\n")
        self.add("programacion/prueba/capitulos/README.md","[01](01-ejemplo.md)\n")
        self.add("programacion/prueba/capitulos/01-ejemplo.md","# Título\n\n[Índice](README.md)\n")
    def tearDown(self):
        self.tmp.cleanup()
    def add(self, name, text):
        p=self.root/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(text,encoding="utf-8")
    def test_inventario(self):
        rows, events = check(self.root)
        self.assertEqual(len(rows),1)
        self.assertFalse(any(e[0]=="ERROR" for e in events))
        self.assertEqual(rows[0]["revision_pedagogica"],"pendiente de revisión humana/semántica")
    def test_enlace_real_roto(self):
        self.add("README.md","[Roto](ausente.md)\n")
        self.assertTrue(any(e[0]=="ERROR" and "enlace roto" in e[3] for e in check(self.root)[1]))
    def test_enlace_literal_y_codigo(self):
        self.add("README.md","Ejemplo `[Roto](ausente.md)`\n~~~md\n[Roto](ausente.md)\n~~~\n")
        self.assertFalse(any(e[0]=="ERROR" for e in check(self.root)[1]))
    def test_encabezados_repetidos(self):
        self.add("programacion/prueba/capitulos/01-ejemplo.md","# Título\n## Criterio\n## Criterio\n")
        self.assertTrue(any("encabezado repetido" in e[3] for e in check(self.root)[1]))
    def test_svg_invalido(self):
        self.add("mal.svg","<svg>")
        self.assertTrue(any(e[0]=="ERROR" and "SVG XML inválido" in e[3] for e in check(self.root)[1]))
    def test_alt_ausente(self):
        self.add("README.md","![](falso.svg)\n")
        self.assertTrue(any(e[0]=="ERROR" and "texto alternativo" in e[3] for e in check(self.root)[1]))
    def test_recuento_global(self):
        self.add("README.md","2 capítulos en 1 guías\n")
        self.assertTrue(any(e[0]=="ERROR" and "recuento global" in e[3] for e in check(self.root)[1]))

if __name__=="__main__":
    unittest.main()
