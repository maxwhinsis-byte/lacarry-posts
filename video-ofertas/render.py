"""Arma el video de ofertas de las pantallas del súper, con la temática de Navidad y Año Nuevo.

Dibuja cada fotograma a 1280×720 con PIL, lo codifica por tramos y une todo con el concat
demuxer. La versión del video sale de config/*.json (fuentes, textos, cada cuánto va el mini-corte).

    python video-ofertas/render.py --config video-ofertas/config/normal.json --prueba
    python video-ofertas/render.py --config video-ofertas/config/normal.json
"""
import argparse
import json
import math
import multiprocessing
import os
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ANCHO, ALTO = 1280, 720
FPS = 30
CUADROS_PORTADA = 6 * FPS
CUADROS_OFERTA = 5 * FPS
CUADROS_CORTE = 2 * FPS
CUADROS_CIERRE = 6 * FPS
ENTRADA = 12  # 0,4 s
SALIDA = 11

# Márgenes pensados para el recorte de bordes de una tele vieja
ANCHO_TARJETA = 1090
RADIO = 24

AQUI = Path(__file__).parent
RECURSOS = AQUI / "recursos"
FUENTE_FUERTE = RECURSOS / "BarlowCondensed-ExtraBold.ttf"
FUENTE_MEDIA = RECURSOS / "BarlowCondensed-SemiBold.ttf"

NOCHE = (5, 15, 42)
NOCHE_CLARA = (16, 42, 100)
AZUL_FRIO = (30, 74, 156)
AZUL_HONDO = (10, 62, 104)
DORADO = (240, 186, 64)
DORADO_CLARO = (255, 238, 172)
DORADO_OSCURO = (170, 104, 18)
ROJO = (206, 34, 46)
VERDE = (26, 128, 66)
BLANCO_CALIDO = (255, 247, 230)
COLORES_LUCES = [(255, 196, 70), (234, 48, 56), (70, 200, 100), (255, 244, 214), (80, 156, 255)]

COMPARTE_ENCODE = [
    "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-level", "4.0",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-r", str(FPS), "-g", str(2 * FPS), "-keyint_min", str(2 * FPS), "-sc_threshold", "0",
    "-b:v", "2200k", "-maxrate", "2500k", "-bufsize", "5000k", "-an", "-movflags", "+faststart",
]


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def salida_suave(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def rebote(x):
    """Escala con un pequeño pasado de largo, para las entradas con ritmo."""
    x = min(max(x, 0.0), 1.0)
    c = 1.4
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def con_alfa(capa, alfa):
    if alfa >= .999:
        return capa
    copia = capa.copy()
    copia.putalpha(capa.getchannel("A").point(lambda v: int(v * alfa)))
    return copia


def pegar(lienzo, capa, cx, cy, escala=1.0, alfa=1.0):
    """Pega una capa RGBA centrada en (cx, cy)."""
    if alfa <= .003 or escala <= .01:
        return
    if abs(escala - 1) > .002:
        capa = capa.resize((max(1, round(capa.width * escala)), max(1, round(capa.height * escala))), Image.BICUBIC)
    capa = con_alfa(capa, alfa)
    lienzo.paste(capa, (round(cx - capa.width / 2), round(cy - capa.height / 2)), capa)


def texto(contenido, ruta_fuente, tam, color, sombra=(0, 0, 0, 150)):
    fuente = ImageFont.truetype(str(ruta_fuente), tam)
    margen = 24
    caja = fuente.getbbox(contenido)
    capa = Image.new("RGBA", (caja[2] - caja[0] + margen * 2, caja[3] - caja[1] + margen * 2), (0, 0, 0, 0))
    posicion = (margen - caja[0], margen - caja[1])
    if sombra:
        base = Image.new("L", capa.size, 0)
        ImageDraw.Draw(base).text((posicion[0], posicion[1] + 4), contenido, font=fuente, fill=255)
        difusa = base.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * sombra[3] / 255))
        capa.paste(Image.new("RGBA", capa.size, sombra[:3] + (255,)), (0, 0), difusa)
    ImageDraw.Draw(capa).text(posicion, contenido, font=fuente, fill=color + (255,))
    return capa


def texto_dorado(contenido, ruta_fuente, tam, borde=3):
    """Letras con degradado dorado, contorno tostado y sombra, como los títulos de las cenefas."""
    fuente = ImageFont.truetype(str(ruta_fuente), tam)
    margen = 26 + borde
    caja = fuente.getbbox(contenido, stroke_width=borde)
    tam_capa = (caja[2] - caja[0] + margen * 2, caja[3] - caja[1] + margen * 2)
    posicion = (margen - caja[0], margen - caja[1])
    letras = Image.new("L", tam_capa, 0)
    ImageDraw.Draw(letras).text(posicion, contenido, font=fuente, fill=255)
    contorno = Image.new("L", tam_capa, 0)
    ImageDraw.Draw(contorno).text(posicion, contenido, font=fuente, fill=255, stroke_width=borde)

    y = np.arange(tam_capa[1], dtype=np.float32)
    marcas = [margen, margen + (tam_capa[1] - 2 * margen) * .48, tam_capa[1] - margen]
    canales = [np.interp(y, marcas, [DORADO_CLARO[k], DORADO[k], DORADO_OSCURO[k]]) for k in range(3)]
    degradado = np.repeat(np.stack(canales, axis=1)[:, None, :], tam_capa[0], axis=1)

    capa = Image.new("RGBA", tam_capa, (0, 0, 0, 0))
    sombra = ImageChops.offset(contorno, 0, 6).filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * .75))
    capa.paste(Image.new("RGBA", tam_capa, (4, 8, 24, 255)), (0, 0), sombra)
    capa.paste(Image.new("RGBA", tam_capa, (92, 52, 8, 255)), (0, 0), contorno)
    capa.paste(Image.fromarray(degradado.astype(np.uint8), "RGB").convert("RGBA"), (0, 0), letras)
    return capa


def ajustado(fabrica, contenido, ruta_fuente, ancho_max, tam_max, *resto):
    """Achica la letra hasta que el texto entre en ancho_max."""
    tam = tam_max
    while ImageFont.truetype(str(ruta_fuente), tam).getlength(contenido) > ancho_max:
        tam -= 2
    return fabrica(contenido, ruta_fuente, tam, *resto)


def con_brillo(capa, avance, banda=58):
    """Pasa una franja de luz en diagonal sobre las letras (avance de 0 a 1)."""
    if not 0 <= avance <= 1:
        return capa
    mascara = Image.new("L", capa.size, 0)
    c = -banda * 2 + avance * (capa.width + banda * 4)
    alto = capa.height
    ImageDraw.Draw(mascara).polygon([(c - banda, alto), (c, alto), (c + banda * 1.6, 0), (c + banda * .6, 0)], fill=215)
    mascara = ImageChops.multiply(mascara.filter(ImageFilter.GaussianBlur(9)), capa.getchannel("A"))
    copia = capa.copy()
    copia.paste((255, 253, 236, 255), (0, 0, capa.width, capa.height), mascara)
    return copia


def destello_estrella(tam):
    """Destello dorado de cuatro puntas."""
    escala = 3
    lado = tam * escala
    capa = Image.new("L", (lado, lado), 0)
    d = ImageDraw.Draw(capa)
    c = lado / 2
    d.polygon([(c, 0), (c + lado * .045, c - lado * .045), (lado, c), (c + lado * .045, c + lado * .045),
               (c, lado), (c - lado * .045, c + lado * .045), (0, c), (c - lado * .045, c - lado * .045)], fill=255)
    capa = capa.filter(ImageFilter.GaussianBlur(escala)).resize((tam, tam), Image.LANCZOS)
    halo_centro = Image.new("L", (tam, tam), 0)
    ImageDraw.Draw(halo_centro).ellipse((tam * .3, tam * .3, tam * .7, tam * .7), fill=120)
    capa = ImageChops.lighter(capa, halo_centro.filter(ImageFilter.GaussianBlur(tam / 10)))
    salida = Image.new("RGBA", (tam, tam), (255, 244, 200, 255))
    salida.putalpha(capa)
    return salida


def halo(tam, color, fuerza=255):
    """Brillo redondo difuso, para luces y chispas."""
    capa = Image.new("L", (tam, tam), 0)
    ImageDraw.Draw(capa).ellipse((tam * .3, tam * .3, tam * .7, tam * .7), fill=fuerza)
    salida = Image.new("RGBA", (tam, tam), color + (255,))
    salida.putalpha(capa.filter(ImageFilter.GaussianBlur(tam / 8)))
    return salida


def chispa(color, tam=30, centro=6):
    """Partícula de fuego artificial o lucecita: halo de color con centro claro."""
    capa = halo(tam, color)
    nucleo = Image.new("L", (tam, tam), 0)
    ImageDraw.Draw(nucleo).ellipse(((tam - centro) / 2, (tam - centro) / 2, (tam + centro) / 2, (tam + centro) / 2), fill=255)
    claro = tuple(min(255, c + 150) for c in color)
    capa.paste(claro + (255,), (0, 0, tam, tam), nucleo.filter(ImageFilter.GaussianBlur(.8)))
    return capa


def copo(radio, fuerza):
    lado = radio * 4
    mascara = Image.new("L", (lado, lado), 0)
    ImageDraw.Draw(mascara).ellipse((radio * 1.2, radio * 1.2, lado - radio * 1.2, lado - radio * 1.2), fill=fuerza)
    capa = Image.new("RGBA", (lado, lado), (255, 255, 255, 0))
    capa.putalpha(mascara.filter(ImageFilter.GaussianBlur(radio * .45)))
    return capa


def lamparita(color):
    e = 4
    capa = Image.new("RGBA", (14 * e, 22 * e), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rectangle((4 * e, 0, 10 * e, 6 * e), fill=(36, 58, 40, 255))
    d.ellipse((1 * e, 4 * e, 13 * e, 21 * e), fill=color + (255,))
    d.ellipse((3.5 * e, 7 * e, 6.5 * e, 12 * e), fill=(255, 255, 255, 170))
    return capa.resize((14, 22), Image.LANCZOS)


def estrella_cinco(d, cx, cy, radio, relleno, contorno, grosor):
    puntos = []
    for k in range(10):
        r = radio if k % 2 == 0 else radio * .42
        a = -math.pi / 2 + k * math.pi / 5
        puntos.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(puntos, fill=relleno, outline=contorno, width=grosor)


def guirnalda():
    """Cable con tres combas a lo ancho de la parte de arriba y las lamparitas que cuelgan de él."""
    e = 2
    alto = 110
    capa = Image.new("RGBA", (ANCHO * e, alto * e), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    lamparitas = []
    bordes = [-30, 400, 860, 1310]
    color = 0
    for a, b in zip(bordes, bordes[1:]):
        punto = lambda u: (a + (b - a) * u, 8 + 54 * math.sin(math.pi * u))
        d.line([tuple(v * e for v in punto(k / 60)) for k in range(61)], fill=(18, 52, 30, 255), width=3 * e)
        for k in range(9):
            x, y = punto(.07 + k * .86 / 8)
            lamparitas.append((x, y + 12, color % len(COLORES_LUCES)))
            color += 1
    return capa.resize((ANCHO, alto), Image.LANCZOS), lamparitas


def arbol():
    """Árbol de Navidad dibujado con formas simples, con regalos al pie. Devuelve capa, luces y punta."""
    e = 3
    ancho, alto = 380, 560
    capa = Image.new("RGBA", (ancho * e, alto * e), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    azar = random.Random(12)
    cx = ancho / 2
    s = lambda *v: tuple(x * e for x in v)

    d.rectangle(s(cx - 22, 470, cx + 22, 520), fill=(96, 58, 30, 255))
    oscuro, claro = (14, 88, 48, 255), (32, 134, 72, 255)
    pisos = [(70, 212, 156), (158, 334, 238), (262, 476, 330)]
    adornos, luces = [], []
    for y0, y1, w in pisos:
        d.polygon([s(cx, y0), s(cx - w / 2, y1), s(cx + w / 2, y1)], fill=oscuro)
        d.polygon([s(cx, y0), s(cx - w / 2, y1), s(cx - w * .06, y1)], fill=claro)
        n = max(4, int(w / 30))
        for k in range(n):
            x = cx - w / 2 + (k + .5) * w / n
            r = w / n / 2
            d.ellipse(s(x - r, y1 - r * .8, x + r, y1 + r * .8), fill=claro if x < cx - w * .06 else oscuro)
        medio = lambda y: w / 2 * (y - y0) / (y1 - y0)
        ya, yb = y0 + .45 * (y1 - y0), y0 + .78 * (y1 - y0)
        puntos = []
        for k in range(41):
            u = k / 40
            y = ya + (yb - ya) * u + 12 * math.sin(math.pi * u)
            puntos.append(s(cx + (-1 + 2 * u) * medio(y) * .9, y))
        d.line(puntos, fill=DORADO + (255,), width=5 * e)
        for _ in range(int(w / 52)):
            y = azar.uniform(y0 + .4 * (y1 - y0), y1 - .1 * (y1 - y0))
            adornos.append((cx + azar.uniform(-.72, .72) * medio(y), y, azar.uniform(10, 14),
                            azar.choice([ROJO, DORADO, (40, 112, 220), BLANCO_CALIDO])))
        for _ in range(int(w / 40)):
            y = azar.uniform(y0 + .3 * (y1 - y0), y1 - .05 * (y1 - y0))
            luces.append((cx + azar.uniform(-.8, .8) * medio(y), y, azar.randrange(len(COLORES_LUCES)), azar.uniform(0, 6.28)))
    for x, y, r, color in adornos:
        d.line(s(x, y - r - 5, x, y - r), fill=(200, 170, 90, 255), width=e)
        d.ellipse(s(x - r, y - r, x + r, y + r), fill=color + (255,))
        d.ellipse(s(x - r * .55, y - r * .6, x - r * .1, y - r * .15), fill=(255, 255, 255, 150))

    for x0, y0, ancho_caja, alto_caja, caja, cinta in [(cx - 150, 478, 86, 62, ROJO, DORADO),
                                                         (cx + 66, 490, 74, 50, (36, 96, 200), DORADO_CLARO),
                                                         (cx - 52, 500, 60, 40, DORADO, ROJO)]:
        d.rounded_rectangle(s(x0, y0, x0 + ancho_caja, y0 + alto_caja), radius=4 * e, fill=caja + (255,))
        d.rectangle(s(x0 + ancho_caja / 2 - 5, y0, x0 + ancho_caja / 2 + 5, y0 + alto_caja), fill=cinta + (255,))
        d.ellipse(s(x0 + ancho_caja / 2 - 18, y0 - 12, x0 + ancho_caja / 2, y0 + 2), outline=cinta + (255,), width=4 * e)
        d.ellipse(s(x0 + ancho_caja / 2, y0 - 12, x0 + ancho_caja / 2 + 18, y0 + 2), outline=cinta + (255,), width=4 * e)

    estrella_cinco(d, cx * e, 62 * e, 40 * e, DORADO + (255,), DORADO_OSCURO + (255,), 2 * e)
    return capa.resize((ancho, alto), Image.LANCZOS), luces, (cx, 62)


class Nieve:
    """Copos en función del cuadro global: cualquier tramo se puede dibujar por separado."""

    def __init__(self, cantidad, semilla):
        azar = random.Random(semilla)
        moldes = {r: copo(r, 100 + r * 24) for r in (1, 2, 3, 4, 5)}
        self.copos = []
        for _ in range(cantidad):
            r = azar.choices((1, 2, 3, 4, 5), weights=(4, 5, 3, 2, 1))[0]
            self.copos.append((moldes[r], azar.uniform(0, ANCHO), azar.uniform(0, ALTO + 40),
                               (12 + r * 8) * azar.uniform(.85, 1.15), azar.uniform(8, 26), azar.uniform(.25, .7),
                               azar.uniform(0, 6.28)))

    def dibujar(self, lienzo, cuadro):
        t = cuadro / FPS
        for sprite, x0, y0, v, vaiven, ritmo, fase in self.copos:
            y = (y0 + v * t) % (ALTO + 40) - 20 - sprite.height / 2
            x = (x0 + vaiven * math.sin(ritmo * t + fase)) % (ANCHO + 20) - 10 - sprite.width / 2
            lienzo.paste(sprite, (int(x), int(y)), sprite)


class Fondo:
    """Noche azul que se mueve lento, con luces cálidas desenfocadas, destellos dorados y nieve."""

    def __init__(self):
        azar = np.random.default_rng(4)
        self.ruido = azar.integers(-2, 3, (ALTO, ANCHO, 1), dtype=np.int16)
        y, x = np.mgrid[0:36, 0:64].astype(np.float32)
        self.x, self.y = x / 63, y / 35
        self.nieve = Nieve(80, 11)
        generador = random.Random(5)
        self.luces = []
        for _ in range(8):
            lado = generador.randint(110, 240)
            luz = Image.new("L", (lado, lado), 0)
            ImageDraw.Draw(luz).ellipse((lado * .2, lado * .2, lado * .8, lado * .8), fill=generador.randint(22, 42))
            color = generador.choice([(255, 214, 120), (255, 190, 90), (255, 236, 190), (150, 190, 255)])
            capa = Image.new("RGBA", (lado, lado), color + (0,))
            capa.putalpha(luz.filter(ImageFilter.GaussianBlur(lado / 10)))
            self.luces.append((capa, generador.uniform(0, ANCHO), generador.uniform(0, ALTO),
                               generador.uniform(.03, .07), generador.uniform(0, 6.28)))
        estrellas = {tam: destello_estrella(tam) for tam in (26, 38, 54)}
        self.destellos = [(estrellas[generador.choice(list(estrellas))], generador.uniform(20, ANCHO - 20),
                           generador.uniform(20, ALTO - 20), generador.uniform(1.2, 2.4), generador.uniform(0, 6.28))
                          for _ in range(12)]

    def dibujar(self, cuadro):
        t = cuadro / FPS
        cx1, cy1 = .5 + .42 * math.sin(t * .11), .45 + .35 * math.cos(t * .08)
        cx2, cy2 = .5 - .44 * math.cos(t * .07), .6 + .3 * math.sin(t * .13)
        mezcla1 = np.exp(-((self.x - cx1) ** 2 + (self.y - cy1) ** 2) * 4.2)[..., None]
        mezcla2 = np.exp(-((self.x - cx2) ** 2 + (self.y - cy2) ** 2) * 5.0)[..., None]
        vertical = (self.y * .9)[..., None]
        rgb = np.array(NOCHE, np.float32) * (1 - vertical) + np.array(NOCHE_CLARA, np.float32) * vertical
        rgb = rgb * (1 - mezcla1 * .7) + np.array(AZUL_FRIO, np.float32) * mezcla1 * .7
        rgb = rgb * (1 - mezcla2 * .55) + np.array(AZUL_HONDO, np.float32) * mezcla2 * .55
        chico = Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGB")
        grande = np.asarray(chico.resize((ANCHO, ALTO), Image.BICUBIC), dtype=np.int16)
        lienzo = Image.fromarray((grande + self.ruido).clip(0, 255).astype(np.uint8), "RGB")
        for capa, x, y, velocidad, fase in self.luces:
            px = x + 90 * math.sin(t * velocidad + fase)
            py = y + 60 * math.cos(t * velocidad * 1.3 + fase)
            lienzo.paste(capa, (int(px - capa.width / 2), int(py - capa.height / 2)), capa)
        for estrella, x, y, ritmo, fase in self.destellos:
            brillo = max(0.0, math.sin(t * ritmo + fase)) ** 3
            pegar(lienzo, estrella, x, y, 1, .85 * brillo)
        self.nieve.dibujar(lienzo, cuadro)
        return lienzo


class Recursos:
    def __init__(self, config):
        self.config = config
        self.logo = Image.open(RECURSOS / "logo.png").convert("RGBA")
        self.logo_chico = self.logo.resize((70, 70), Image.LANCZOS)
        self.fondo = Fondo()
        self.estrella = destello_estrella(120)
        self.halos = [halo(56, color) for color in COLORES_LUCES]
        self.lucecitas = [chispa(color, 26, 5) for color in COLORES_LUCES]
        self.lamparitas = [lamparita(color) for color in COLORES_LUCES]
        self.cable, self.bombitas = guirnalda()
        self.arbol, self.luces_arbol, self.punta = arbol()
        self.resplandor = halo(330, DORADO, 150)
        self.portada = self._capas_portada()
        self.cierre = self._capas_cierre()
        self.corte = self._capas_corte()
        self.fuegos = self._fuegos()

    def _capas_portada(self):
        linea = lambda contenido: texto(contenido, FUENTE_MEDIA, 74, BLANCO_CALIDO)
        subtitulo = texto(self.config["subtitulo"], FUENTE_MEDIA, 46, BLANCO_CALIDO)
        adornado = Image.new("RGBA", (subtitulo.width + 150, subtitulo.height), (0, 0, 0, 0))
        adornado.paste(subtitulo, (75, 0), subtitulo)
        d = ImageDraw.Draw(adornado)
        medio = subtitulo.height // 2 + 2
        for x0 in (14, adornado.width - 82):
            d.line((x0, medio, x0 + 68, medio), fill=DORADO + (255,), width=3)
        return {
            "linea1": linea(self.config["bienvenida"][0]),
            "linea2": linea(self.config["bienvenida"][1]),
            "mes": ajustado(texto_dorado, self.config["mes"] + "!", FUENTE_FUERTE, 700, 178, 4),
            "subtitulo": adornado,
            "logo": self.logo.resize((176, 176), Image.LANCZOS),
        }

    def _capas_cierre(self):
        return {
            "logo": self.logo.resize((150, 150), Image.LANCZOS),
            "cuenta": [texto_dorado(n, FUENTE_FUERTE, 260, 5) for n in ("3", "2", "1")],
            "saludo": [ajustado(texto_dorado, linea, FUENTE_FUERTE, 1060, 96, 3) for linea in self.config["saludo"]],
            "vigencia": ajustado(texto, self.config["vigencia"], FUENTE_MEDIA, 1040, 52, BLANCO_CALIDO),
            "aclaracion": texto(self.config["aclaracion"], FUENTE_MEDIA, 34, (214, 224, 244)),
            "gracias": texto(self.config["agradecimiento"], FUENTE_FUERTE, 62, BLANCO_CALIDO),
        }

    def _capas_corte(self):
        lado = 900
        rayos = Image.new("L", (lado, lado), 0)
        d = ImageDraw.Draw(rayos)
        for k in range(18):
            a = k / 18 * 2 * math.pi
            d.polygon([(lado / 2, lado / 2),
                       (lado / 2 + lado * math.cos(a - .05), lado / 2 + lado * math.sin(a - .05)),
                       (lado / 2 + lado * math.cos(a + .05), lado / 2 + lado * math.sin(a + .05))], fill=70)
        centro = Image.new("L", (lado, lado), 0)
        ImageDraw.Draw(centro).ellipse((190, 190, lado - 190, lado - 190), fill=255)
        rayos = ImageChops.multiply(rayos.filter(ImageFilter.GaussianBlur(6)), centro.filter(ImageFilter.GaussianBlur(70)))
        capa = Image.new("RGBA", (lado, lado), (255, 222, 130, 0))
        capa.putalpha(rayos)
        return {
            "rayos": capa,
            "frases": [ajustado(texto_dorado, frase, FUENTE_FUERTE, 1080, 132, 4) for frase in self.config["frases_corte"]],
        }

    def _fuegos(self):
        """Estallidos del cierre: (inicio, x, y, chispa, partículas, vida)."""
        azar = random.Random(31)
        chispas = [chispa(color) for color in [(255, 206, 90), (255, 90, 80), (255, 246, 220), (110, 230, 130), (255, 180, 60)]]
        plan = [(1.45, 640, 300, 0, 48), (1.9, 190, 190, 1, 34), (2.3, 1090, 170, 2, 34), (2.85, 300, 560, 3, 30),
                (3.25, 1010, 560, 4, 30), (3.7, 150, 330, 0, 32), (4.15, 1130, 360, 1, 32), (4.6, 240, 140, 2, 30),
                (5.0, 1040, 150, 0, 30)]
        fuegos = []
        for inicio, x, y, color, cantidad in plan:
            particulas = []
            for k in range(cantidad):
                angulo = k / cantidad * 2 * math.pi + azar.uniform(-.08, .08)
                particulas.append((math.cos(angulo), math.sin(angulo), azar.uniform(150, 230) * (1.25 if cantidad > 40 else 1)))
            fuegos.append((inicio, x, y, chispas[color], particulas, 1.5))
        return fuegos


class Tarjetas:
    def __init__(self, carpeta):
        self.archivos = sorted(Path(carpeta).glob("*.png"))
        if not self.archivos:
            sys.exit("No hay tarjetas: corré primero recortar.py")
        with Image.open(self.archivos[0]) as primera:
            self.alto = round(ANCHO_TARJETA * primera.height / primera.width)
        self.x = (ANCHO - ANCHO_TARJETA) // 2
        self.y = (ALTO - self.alto) // 2
        self.mascara = tarjeta_mascara(ANCHO_TARJETA, self.alto)
        margen = 40
        sombra = Image.new("L", (ANCHO_TARJETA + margen * 2, self.alto + margen * 2), 0)
        ImageDraw.Draw(sombra).rounded_rectangle((margen, margen + 6, margen + ANCHO_TARJETA, margen + self.alto + 6),
                                                 RADIO, fill=165)
        self.sombra = sombra.filter(ImageFilter.GaussianBlur(14))
        self.sombra_pos = (self.x - margen, self.y - margen)
        self.negro = Image.new("RGB", self.sombra.size, (2, 6, 20))

    def buscar(self, pagina):
        return next(i for i, a in enumerate(self.archivos) if f"_p{pagina:03d}_" in a.stem)

    def cargar(self, indice):
        with Image.open(self.archivos[indice]) as imagen:
            return imagen.convert("RGB").resize((ANCHO_TARJETA, self.alto), Image.LANCZOS)

    def dibujar(self, lienzo, tarjeta, escala, alfa):
        if alfa <= .003:
            return
        mascara_sombra = self.sombra if alfa >= .999 else self.sombra.point(lambda v: int(v * alfa))
        lienzo.paste(self.negro, self.sombra_pos, mascara_sombra)
        mascara = self.mascara
        x, y = self.x, self.y
        if abs(escala - 1) > .001:
            tam = (round(ANCHO_TARJETA * escala), round(self.alto * escala))
            tarjeta = tarjeta.resize(tam, Image.BILINEAR)
            mascara = mascara.resize(tam, Image.BILINEAR)
            x, y = (ANCHO - tam[0]) // 2, self.y + (self.alto - tam[1]) // 2
        if alfa < .999:
            mascara = mascara.point(lambda v: int(v * alfa))
        lienzo.paste(tarjeta, (x, y), mascara)


def tarjeta_mascara(ancho, alto):
    mascara = Image.new("L", (ancho * 3, alto * 3), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, ancho * 3 - 1, alto * 3 - 1), RADIO * 3, fill=255)
    return mascara.resize((ancho, alto), Image.LANCZOS)


def poner_logo(lienzo, rec):
    lienzo.paste(rec.logo_chico, (24, 22), rec.logo_chico)


def poner_guirnalda(lienzo, rec, t, caida=0.0, alfa=1.0):
    if alfa <= .003:
        return
    pegar(lienzo, rec.cable, ANCHO / 2, rec.cable.height / 2 + caida, 1, alfa)
    for i, (x, y, color) in enumerate(rec.bombitas):
        brillo = .5 + .5 * math.sin(t * 2.6 + i * 1.7)
        pegar(lienzo, rec.halos[color], x, y + caida, 1, alfa * (.25 + .6 * brillo))
        pegar(lienzo, rec.lamparitas[color], x, y + caida, 1, alfa)


def poner_fuego(lienzo, rec, fuego, t):
    inicio, cx, cy, sprite, particulas, vida = fuego
    edad = t - inicio
    if edad < 0 or edad > vida:
        return
    if edad < .25:
        pegar(lienzo, rec.resplandor, cx, cy, .6 + edad * 3, (1 - edad / .25))
    for dx, dy, velocidad in particulas:
        for k, atras in enumerate((0, .04, .08, .12)):
            e = edad - atras
            if e <= 0:
                continue
            recorrido = velocidad * e * (1 - .32 * e)
            alfa = (1 - edad / vida) ** 1.1 * (1, .6, .35, .2)[k]
            pegar(lienzo, sprite, cx + dx * recorrido, cy + dy * recorrido + 55 * e * e, 1 - .15 * k, alfa)


def escena_portada(rec, f, global_f):
    t = f / FPS
    c = rec.portada
    lienzo = rec.fondo.dibujar(global_f)
    aparece = lambda inicio, dura=.45: suave((t - inicio) / dura)
    desliza = lambda inicio: (1 - salida_suave((t - inicio) / .5)) * 46

    arbol_x = 1010
    arbol_y = 712 - rec.arbol.height / 2 + (1 - salida_suave((t - .3) / .9)) * 280
    alfa_arbol = aparece(.3, .5)
    pegar(lienzo, rec.arbol, arbol_x, arbol_y, 1, alfa_arbol)
    esquina = (arbol_x - rec.arbol.width / 2, arbol_y - rec.arbol.height / 2)
    for x, y, color, fase in rec.luces_arbol:
        brillo = .5 + .5 * math.sin(t * 3.1 + fase)
        pegar(lienzo, rec.lucecitas[color], esquina[0] + x, esquina[1] + y, 1, alfa_arbol * aparece(1.0) * (.3 + .7 * brillo))
    punta = (esquina[0] + rec.punta[0], esquina[1] + rec.punta[1])
    pegar(lienzo, rec.estrella, *punta, (.55 + .55 * rebote((t - 1.2) / .5)) * (.9 + .1 * math.sin(t * 4)), aparece(1.2, .3))

    poner_guirnalda(lienzo, rec, t, -(1 - salida_suave((t - .1) / .7)) * 100, aparece(.1, .4))

    izquierda = 440
    pegar(lienzo, rec.resplandor, izquierda, 140, .85, .55 * aparece(.2, .5))
    pegar(lienzo, c["logo"], izquierda, 140, .55 + .45 * rebote((t - .2) / .6), aparece(.2, .3))
    pegar(lienzo, c["linea1"], izquierda - desliza(.7), 272, 1, aparece(.7))
    pegar(lienzo, c["linea2"], izquierda - desliza(1.0), 346, 1, aparece(1.0))

    mes = c["mes"]
    for inicio in (2.3, 4.0):
        mes = con_brillo(mes, (t - inicio) / .8)
    pegar(lienzo, mes, izquierda, 468, .7 + .3 * rebote((t - 1.4) / .55), aparece(1.4, .3))
    if t > 1.9:
        for dx, dy, tam, fase in ((-330, -70, .55, 0), (310, -82, .7, 1.7), (-280, 74, .4, 3.1), (350, 60, .45, 4.3)):
            brillo = .5 + .5 * math.sin(t * 4.3 + fase)
            pegar(lienzo, rec.estrella, izquierda + dx, 468 + dy, tam * (.6 + .4 * brillo), aparece(1.9) * (.3 + .7 * brillo))
    pegar(lienzo, c["subtitulo"], izquierda, 600 + (1 - salida_suave((t - 2.1) / .5)) * 30, 1, aparece(2.1))

    restantes = CUADROS_PORTADA - f
    if restantes <= 12:
        return Image.blend(rec.fondo.dibujar(global_f), lienzo, (restantes - 1) / 12)
    return lienzo


def escena_cierre(rec, f, global_f):
    t = f / FPS
    c = rec.cierre
    lienzo = rec.fondo.dibujar(global_f)
    aparece = lambda inicio, dura=.45: suave((t - inicio) / dura)
    sube = lambda inicio: (1 - salida_suave((t - inicio) / .5)) * 26

    poner_guirnalda(lienzo, rec, t, -(1 - salida_suave((t - .1) / .7)) * 100, aparece(.1, .4))
    for fuego in rec.fuegos:
        poner_fuego(lienzo, rec, fuego, t)
    for k, numero in enumerate(c["cuenta"]):
        local = t - .05 - k * .48
        if 0 <= local < .48:
            alfa = suave(local / .1) * (1 - suave((local - .34) / .14))
            pegar(lienzo, numero, ANCHO / 2, 360, 1.3 - .3 * salida_suave(local / .25), alfa)

    pegar(lienzo, rec.resplandor, ANCHO / 2, 112, .7, .5 * aparece(.2, .5))
    pegar(lienzo, c["logo"], ANCHO / 2, 112, .7 + .3 * rebote((t - .2) / .6), aparece(.2, .3))
    for i, linea in enumerate(c["saludo"]):
        inicio = 1.55 + i * .22
        for brillo in (3.0, 4.4):
            linea = con_brillo(linea, (t - brillo - i * .15) / .8)
        pegar(lienzo, linea, ANCHO / 2, 262 + i * 92, .75 + .25 * rebote((t - inicio) / .55), aparece(inicio, .3))
    pegar(lienzo, c["vigencia"], ANCHO / 2, 458 + sube(2.1), 1, aparece(2.1))
    pegar(lienzo, c["aclaracion"], ANCHO / 2, 506, 1, aparece(2.35))
    pegar(lienzo, c["gracias"], ANCHO / 2, 592 + sube(2.6), 1, aparece(2.6))

    restantes = CUADROS_CIERRE - f
    if restantes <= 15:
        return Image.blend(Image.new("RGB", (ANCHO, ALTO)), lienzo, (restantes - 1) / 15)
    return lienzo


def escena_oferta(rec, tarjetas, tarjeta, f, global_f):
    lienzo = rec.fondo.dibujar(global_f)
    if f < ENTRADA:
        p = (f + 1) / ENTRADA
        tarjetas.dibujar(lienzo, tarjeta, .955 + .045 * salida_suave(p), suave(p))
    elif f >= CUADROS_OFERTA - SALIDA:
        tarjetas.dibujar(lienzo, tarjeta, 1, 1 - suave((f - (CUADROS_OFERTA - SALIDA) + 1) / SALIDA))
    else:
        tarjetas.dibujar(lienzo, tarjeta, 1, 1)
    poner_logo(lienzo, rec)
    return lienzo


def escena_corte(rec, numero, f, global_f):
    t = f / FPS
    lienzo = rec.fondo.dibujar(global_f)
    alfa = suave(t / .3) * (1 - suave((f - CUADROS_CORTE + 10) / 10))
    c = rec.corte
    pegar(lienzo, c["rayos"].rotate(t * 16, Image.BILINEAR), ANCHO / 2, 360, 1, alfa)
    frase = con_brillo(c["frases"][numero % len(c["frases"])], (t - .55) / .8)
    pegar(lienzo, frase, ANCHO / 2, 360, .72 + .28 * rebote(t / .5), alfa)
    for dx, dy, tam, fase in ((-470, -110, 1.0, 0), (-200, -150, .6, 1.6), (430, -120, .85, 2.9), (500, 90, .6, 4.1),
                              (-520, 96, .7, 5.1), (180, 140, .55, .8)):
        brillo = .5 + .5 * math.sin(t * 7 + fase)
        pegar(lienzo, rec.estrella, ANCHO / 2 + dx, 360 + dy, tam * (.6 + .4 * brillo), alfa * (.3 + .7 * brillo))
    poner_logo(lienzo, rec)
    return lienzo


def linea_de_tiempo(config, cantidad):
    """Lista de escenas [(tipo, índice, cuadro_inicial)] y su partición en tramos."""
    cada = config.get("minicorte_cada", 0)
    por_tramo = config.get("ofertas_por_tramo", 20)
    tramos, actual = [], [("portada", 0)]
    for i in range(cantidad):
        actual.append(("oferta", i))
        hecho = i + 1
        if cada and hecho % cada == 0 and hecho < cantidad:
            actual.append(("corte", hecho // cada - 1))
        if hecho % por_tramo == 0 and hecho < cantidad:
            tramos.append(actual)
            actual = []
    actual.append(("cierre", 0))
    tramos.append(actual)

    largos = {"portada": CUADROS_PORTADA, "oferta": CUADROS_OFERTA, "corte": CUADROS_CORTE, "cierre": CUADROS_CIERRE}
    cuadro = 0
    resultado = []
    for tramo in tramos:
        con_inicio = []
        for tipo, indice in tramo:
            con_inicio.append((tipo, indice, cuadro))
            cuadro += largos[tipo]
        resultado.append(con_inicio)
    return resultado, cuadro


def cuadros_de_escena(rec, tarjetas, escena):
    tipo, indice, inicio = escena
    if tipo == "portada":
        for f in range(CUADROS_PORTADA):
            yield escena_portada(rec, f, inicio + f)
    elif tipo == "cierre":
        for f in range(CUADROS_CIERRE):
            yield escena_cierre(rec, f, inicio + f)
    elif tipo == "corte":
        for f in range(CUADROS_CORTE):
            yield escena_corte(rec, indice, f, inicio + f)
    else:
        tarjeta = tarjetas.cargar(indice)
        for f in range(CUADROS_OFERTA):
            yield escena_oferta(rec, tarjetas, tarjeta, f, inicio + f)


def renderizar_tramo(args):
    numero, tramo, config, carpeta_tarjetas, carpeta_tramos, hilos = args
    destino = Path(carpeta_tramos) / f"tramo{numero:03d}.mp4"
    if destino.exists():
        return str(destino)
    temporal = destino.with_suffix(".tmp.mp4")
    rec = Recursos(config)
    tarjetas = Tarjetas(carpeta_tarjetas)
    comando = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ANCHO}x{ALTO}",
               "-r", str(FPS), "-i", "-", *COMPARTE_ENCODE, "-threads", str(hilos), str(temporal)]
    proceso = subprocess.Popen(comando, stdin=subprocess.PIPE)
    for escena in tramo:
        for cuadro in cuadros_de_escena(rec, tarjetas, escena):
            proceso.stdin.write(cuadro.tobytes())
    proceso.stdin.close()
    if proceso.wait() != 0:
        raise RuntimeError(f"ffmpeg falló en el tramo {numero}")
    os.replace(temporal, destino)
    print(f"tramo {numero} listo", flush=True)
    return str(destino)


def prueba(config, carpeta_tarjetas, destino):
    """Fotogramas a tamaño real para validar el diseño antes del render largo."""
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    rec = Recursos(config)
    tarjetas = Tarjetas(carpeta_tarjetas)
    for segundo in (.6, 1.7, 3.0, 4.4):
        f = int(segundo * FPS)
        escena_portada(rec, f, f).save(destino / f"portada-{segundo}.png")
    for nombre, pagina in config["prueba"].items():
        i = tarjetas.buscar(pagina)
        escena_oferta(rec, tarjetas, tarjetas.cargar(i), 75, 400 + 150 * i).save(destino / f"oferta-{nombre}.png")
    i = tarjetas.buscar(next(iter(config["prueba"].values())))
    escena_oferta(rec, tarjetas, tarjetas.cargar(i), 5, 900).save(destino / "oferta-entrando.png")
    for numero in range(len(config["frases_corte"])):
        escena_corte(rec, numero, 30, 3100 + 900 * numero).save(destino / f"corte-{numero + 1}.png")
    for segundo in (.6, 2.0, 4.0):
        f = int(segundo * FPS)
        escena_cierre(rec, f, 40000 + f).save(destino / f"cierre-{segundo}.png")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--trabajo", default="video-ofertas/trabajo")
    parser.add_argument("--salida", default="video-ofertas/salida")
    parser.add_argument("--prueba", action="store_true")
    parser.add_argument("--procesos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf8"))
    trabajo = Path(args.trabajo)
    carpeta_tarjetas = trabajo / "tarjetas"
    if args.prueba:
        prueba(config, carpeta_tarjetas, trabajo / "prueba")
        return

    carpeta_tramos = trabajo / "tramos"
    carpeta_tramos.mkdir(parents=True, exist_ok=True)
    salida = Path(args.salida)
    salida.mkdir(parents=True, exist_ok=True)

    cantidad = len(list(carpeta_tarjetas.glob("*.png")))
    tramos, cuadros = linea_de_tiempo(config, cantidad)
    duracion = cuadros / FPS
    print(f"{cantidad} ofertas, {len(tramos)} tramos, {cuadros} cuadros, {duracion:.1f} s", flush=True)

    tareas = [(i, t, config, str(carpeta_tarjetas), str(carpeta_tramos), 2) for i, t in enumerate(tramos)]
    with multiprocessing.Pool(args.procesos) as pool:
        archivos = pool.map(renderizar_tramo, tareas, chunksize=1)

    lista = trabajo / "tramos.txt"
    lista.write_text("".join(f"file '{Path(a).resolve().as_posix()}'\n" for a in archivos), encoding="utf8")
    solo_video = trabajo / "solo-video.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy",
                    str(solo_video)], check=True)

    musica = trabajo / "musica.wav"
    subprocess.run([sys.executable, str(AQUI / "musica.py"), "--duracion", str(duracion), "--salida", str(musica)],
                   check=True)

    final = salida / f"{config['nombre']}.mp4"
    temporal = final.with_suffix(".tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(solo_video), "-i", str(musica), "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-movflags", "+faststart", str(temporal)],
                   check=True)
    os.replace(temporal, final)
    print(final, flush=True)


if __name__ == "__main__":
    main()
