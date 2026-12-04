#!/usr/bin/env python3
"""Regression tests for the static-site validation gate."""

import importlib.util
import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("generar_sitio", RAIZ / "generar_sitio.py")
generar_sitio = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(generar_sitio)


class ValidacionEstricaTests(unittest.TestCase):
    def test_falla_si_hay_enlaces_o_imagenes_ausentes(self):
        with self.assertRaises(SystemExit) as salida:
            generar_sitio.fallar_si_defectos(["clase.html -> rota.html"], ["clase.html -> imagen.png"])

        self.assertEqual(salida.exception.code, 1)

    def test_no_falla_cuando_la_salida_es_integra(self):
        generar_sitio.fallar_si_defectos([], [])

    def test_falla_si_falta_un_recurso_configurado(self):
        with self.assertRaises(SystemExit) as salida:
            generar_sitio.fallar_si_faltan_entradas_requeridas(
                ["MISSING AUDIO: notebooklm/audio/m00-panorama.m4a"])

        self.assertEqual(salida.exception.code, 1)

    def test_no_falla_si_no_hay_entradas_requeridas_ausentes(self):
        generar_sitio.fallar_si_faltan_entradas_requeridas([])

    def test_reescribe_documentos_de_gobernanza_desde_una_leccion(self):
        generar_sitio.MAPA_PAGINA_ACTUAL = "clase/00-panorama/indice--raiz.html"

        href, valido = generar_sitio.resolver_href("CONTRIBUTING.md", "README.md", {})

        self.assertTrue(valido)
        self.assertEqual(href, "../../CONTRIBUTING.md")

    def test_difiere_carga_y_decodificacion_de_imagenes_de_contenido(self):
        html = generar_sitio.post_proceso('<p><img src="img/diagrama.png" alt="Diagrama"></p>')

        self.assertEqual(
            html,
            '<p><img src="img/diagrama.png" alt="Diagrama" loading="lazy" decoding="async"></p>',
        )

    def test_conserva_sintaxis_valida_en_imagenes_autocerradas(self):
        html = generar_sitio.post_proceso('<p><img src="img/diagrama.svg" alt="Diagrama" /></p>')

        self.assertEqual(
            html,
            '<p><img src="img/diagrama.svg" alt="Diagrama" loading="lazy" decoding="async" /></p>',
        )


if __name__ == "__main__":
    unittest.main()
