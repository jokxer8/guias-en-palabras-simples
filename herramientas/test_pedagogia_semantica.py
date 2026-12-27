"""Pruebas con documentos ficticios: positivos y negativos de cada señal."""
import tempfile
import unittest
from pathlib import Path

from verificar_pedagogia import inspect


class AuditoriaSemanticaTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.route=self.root/"programacion"/"prueba"
        self.put("capitulos/01-inicio.md","# Inicio\n")
        self.put("capitulos/02-dos.md","# Dos\n")
        self.put("capitulos/03-tres.md","# Tres\n")

    def put(self,rel,body):
        path=self.route/rel
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(body,encoding="utf-8")
        return path

    def kinds(self):
        rows,metrics=inspect(self.root)
        return {r[0] for r in rows},metrics

    def modules(self,extra=""):
        self.put("EVALUACION-ACUMULATIVA.md",
                 '# Evaluación\n<a id="eval-1"></a>\n## Módulo 1\n'
                 'Capítulos 01–02\n'
                 '[Volver](capitulos/02-dos.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)\n'+extra)
        self.put("capitulos/02-dos.md","# Dos\n[Evaluación](../EVALUACION-ACUMULATIVA.md#eval-1)\n")

    def test_csv_order_positive_negative(self):
        head="concepto,introduccion,explicacion,primer ejemplo,primera practica,primera evaluacion,requisitos,evidencia\n"
        self.modules()
        self.put("MATRIZ-CONOCIMIENTOS.csv",head+"A,01,02,02,01,Módulo 1,Ninguno,Salida visible\n")
        k,m=self.kinds()
        self.assertIn("DEPENDENCIAS_ORDEN",k)
        self.assertEqual(m["matrices_csv"],1)
        self.put("MATRIZ-CONOCIMIENTOS.csv",head+"A,01,01,01,02,Módulo 1,Ninguno,Salida visible\n")
        self.assertNotIn("DEPENDENCIAS_ORDEN",self.kinds()[0])

    def test_markdown_order_positive_negative(self):
        head="| Concepto | Introducción, explicación y ejemplo | Primera práctica | Primera evaluación | Requisitos | Evidencia |\n|---|---|---|---|---|---|\n"
        self.modules()
        self.put("MATRIZ-CONOCIMIENTOS.md",head+
                 "| A | [02](capitulos/02-dos.md) | [01](capitulos/01-inicio.md) | [Módulo](EVALUACION-ACUMULATIVA.md#eval-1) | Ninguno | Resultado |\n")
        k,m=self.kinds()
        self.assertIn("DEPENDENCIAS_ORDEN",k)
        self.assertEqual(m["matrices_md"],1)
        self.put("MATRIZ-CONOCIMIENTOS.md",head+
                 "| A | [01](capitulos/01-inicio.md) | [02](capitulos/02-dos.md) | [Módulo](EVALUACION-ACUMULATIVA.md#eval-1) | Ninguno | Resultado |\n")
        self.assertNotIn("DEPENDENCIAS_ORDEN",self.kinds()[0])

    def test_matrix_evaluation_and_requirement(self):
        self.modules()
        hdr="concepto,introduccion,explicacion,primer ejemplo,primera practica,primera evaluacion,requisitos,evidencia\n"
        self.put("MATRIZ-CONOCIMIENTOS.csv",hdr+"A,03,03,03,03,Módulo 1,03,Salida\n")
        k,_=self.kinds()
        self.assertIn("DEPENDENCIAS_EVALUACION_FUTURA",k)
        self.assertIn("DEPENDENCIAS_REQUISITO",k)
        self.put("MATRIZ-CONOCIMIENTOS.csv",hdr+"A,02,02,02,02,Módulo 1,01,Salida\n")
        k,_=self.kinds()
        self.assertNotIn("DEPENDENCIAS_EVALUACION_FUTURA",k)
        self.assertNotIn("DEPENDENCIAS_REQUISITO",k)

    def test_matrix_fields_and_literal_pipe(self):
        hdr="| Concepto | Introducción, explicación y ejemplo | Primera práctica | Primera evaluación | Requisitos | Evidencia |\n|---|---|---|---|---|---|\n"
        self.put("MATRIZ-CONOCIMIENTOS.md",hdr+"| OR || | 01 | 01 | Módulo 1 | Ninguno | Resultado |\n")
        self.assertIn("ESTRUCTURA_MATRIZ",self.kinds()[0])
        self.put("MATRIZ-CONOCIMIENTOS.md",hdr+"| OR \\|\\| | 01 | 01 | Módulo 1 | Ninguno |  |\n")
        k,_=self.kinds()
        self.assertNotIn("ESTRUCTURA_MATRIZ",k)
        self.assertIn("DEPENDENCIAS_CAMPOS",k)
        self.put("MATRIZ-CONOCIMIENTOS.md",hdr+"| OR \\|\\| | 01 | 01 | Módulo 1 | Ninguno | Resultado |\n")
        self.assertNotIn("DEPENDENCIAS_CAMPOS",self.kinds()[0])

    def test_no_compara_numeros_de_otra_guia(self):
        self.modules()
        hdr="| Concepto | Introducción, explicación y ejemplo | Primera práctica | Primera evaluación | Requisitos | Evidencia |\n|---|---|---|---|---|---|\n"
        self.put("MATRIZ-CONOCIMIENTOS.md",hdr+"| A | 01 | 01 | Módulo 1 | [Externo](../otra/capitulos/99-apoyo.md) | Resultado |\n")
        self.assertNotIn("DEPENDENCIAS_REQUISITO",self.kinds()[0])

    def test_rectificacion_ancla_existente_y_correspondiente(self):
        self.put("RECTIFICA-EVALUACIONES.md",'# Rectificación\n<a id="eval-1"></a>\n## Módulo 1\n<a id="eval-2"></a>\n## Módulo 2\n')
        self.modules("[Rectificar](RECTIFICA-EVALUACIONES.md)\n")
        self.assertIn("RECTIFICACION_MODULO",self.kinds()[0])
        self.modules("[Rectificar](RECTIFICA-EVALUACIONES.md#eval-2)\n")
        self.assertIn("RECTIFICACION_MODULO",self.kinds()[0])
        self.modules("[Rectificar](RECTIFICA-EVALUACIONES.md#eval-1)\n")
        k,m=self.kinds()
        self.assertNotIn("RECTIFICACION_MODULO",k)
        self.assertEqual(m["modulos_rectificacion_directa"],1)
        self.put("RECTIFICA-EVALUACIONES.md","# Rectificación sin ancla\n")
        self.assertIn("RECTIFICACION_MODULO",self.kinds()[0])

    def test_repaso_futuro_y_aplazamiento_explicito(self):
        self.modules('<a id="recuperacion-1"></a>\n### Recuperación del módulo 1\n')
        link="[recuperación](../EVALUACION-ACUMULATIVA.md#recuperacion-1)"
        self.put("capitulos/01-inicio.md",f"# Inicio\n- **7 días:** resuelve {link}.\n")
        self.assertIn("REPASO_FUTURO",self.kinds()[0])
        self.put("capitulos/01-inicio.md",f"# Inicio\n- **7 días:** resuelve {link} cuando hayas terminado el tramo; si no, repite 24 horas.\n")
        k,m=self.kinds()
        self.assertNotIn("REPASO_FUTURO",k)
        self.assertEqual(m["repasos_de_modulo_diferidos_explicitamente"],1)
        self.put("capitulos/01-inicio.md","# Inicio\n- **7 días:** estudia dos cantidades, comprueba el total.\n")
        self.assertNotIn("REPASO_FUTURO",self.kinds()[0])

    def test_pistas_distribuidas_y_distintas(self):
        def hints(pairs):
            self.put("01-pistas.md","## Reto\n"+"\n".join(f"<details><summary>Pista {n}</summary>{s}</details>" for n,s in pairs))
        hints([(1,"recuerda la regla"),(2,"identifica el dato"),(4,"completa __")])
        self.assertIn("PISTA_DISTRIBUCION",self.kinds()[0])
        hints([(1,"igual"),(2,"igual"),(3,"estrategia"),(4,"completa __")])
        k,_=self.kinds()
        self.assertNotIn("PISTA_DISTRIBUCION",k)
        self.assertIn("PISTA_PROGRESION",k)
        hints([(1,"recuerda la regla"),(2,"identifica el dato"),(3,"elige el límite"),(4,"completa __")])
        k,m=self.kinds()
        self.assertNotIn("PISTA_DISTRIBUCION",k)
        self.assertNotIn("PISTA_PROGRESION",k)
        self.assertEqual(m["pistas_numeradas_totales"],4)
        self.assertEqual(m["pistas_sin_rectificacion_asociada_para_contraste"],4)

    def test_pista_literal_completa_vs_parcial(self):
        self.put("01-rectifica-tu-solucion.md","~~~sql\nSELECT id FROM catalogo WHERE horas<=3;\n~~~\n")
        self.put("capitulos/01-inicio.md","# Inicio\n[Pistas](../01-pistas.md) · [Rectifica](../01-rectifica-tu-solucion.md)\n")
        def hint(value):
            self.put("01-pistas.md","## Reto\n<details><summary>Pista 4</summary>"+value+"</details>\n")
        hint("Modelo incompleto (adáptalo al caso): SELECT id FROM catalogo WHERE horas <= 3")
        self.assertIn("PISTA_POSIBLE_RESPUESTA",self.kinds()[0])
        hint("Modelo incompleto (adáptalo al caso): SELECT id FROM catalogo WHERE horas ___ 3")
        self.assertNotIn("PISTA_POSIBLE_RESPUESTA",self.kinds()[0])

    def test_nota_visible_vs_oculta(self):
        note="**Comprobación del repaso de 30 días:** El original falla con cuatro; la solución cumple."
        self.put("capitulos/01-inicio.md","# Inicio\n"+note+"\n")
        self.assertIn("RESPUESTA_VISIBLE",self.kinds()[0])
        self.put("capitulos/01-inicio.md","# Inicio\n<details><summary>Después del intento</summary>\n"+note+"\n</details>\n")
        self.assertNotIn("RESPUESTA_VISIBLE",self.kinds()[0])

    def test_intervalo_discrimina_interior(self):
        self.modules("Acepta un entero entre 1 y 6. Prueba las entradas -1, 0, 1, 6, 7.\n")
        self.assertIn("CASOS_INTERIORES",self.kinds()[0])
        self.modules("Acepta un entero entre 1 y 6. Prueba las entradas -1, 0, 1, 3, 6, 7.\n")
        self.assertNotIn("CASOS_INTERIORES",self.kinds()[0])


if __name__=="__main__":
    unittest.main()
