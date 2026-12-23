#!/usr/bin/env python3
"""Mete el koi del día (koi/koi.gif) dentro del estanque del pie de los README."""
import base64
import pathlib
import sys

salida = pathlib.Path(sys.argv[1])
salida.mkdir(exist_ok=True)

koi = "data:image/gif;base64," + base64.b64encode(pathlib.Path("koi/koi.gif").read_bytes()).decode()
for lang in ("es", "en"):
    plantilla = pathlib.Path(f"perfil/plantillas/estanque.{lang}.svg").read_text(encoding="utf-8")
    (salida / f"estanque.{lang}.svg").write_text(plantilla.replace("__KOI__", koi), encoding="utf-8")
