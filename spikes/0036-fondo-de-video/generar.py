"""Videos de prueba con el numero de fotograma en 12 barras (blanco = 1). Uso: generar.py <carpeta>"""
import sys, av, numpy as np
from fractions import Fraction
def gen(ruta, codec, fps, seg, ancho, alto, opciones, gop):
    c = av.open(ruta, "w"); s = c.add_stream(codec, rate=fps)
    s.width, s.height, s.pix_fmt = ancho, alto, "yuv420p"; s.options = opciones; s.gop_size = gop
    rng = np.random.default_rng(1); ruido = rng.integers(0, 90, (alto // 8, ancho // 8, 3), np.uint8).repeat(8, 0).repeat(8, 1)
    for n in range(fps * seg):
        im = np.roll(ruido, n * 4, 1).copy()
        for b in range(12):
            im[:alto // 6, b * ancho // 12:(b + 1) * ancho // 12] = 255 if n >> b & 1 else 0
        for p in s.encode(av.VideoFrame.from_ndarray(im, "rgb24")): c.mux(p)
    for p in s.encode(): c.mux(p)
    c.close()
d = sys.argv[1]
def intento(nombre, codecs, *a):
    for codec, op in codecs:
        try: gen(f"{d}/{nombre}", codec, *a[:-1], op, a[-1]); print(nombre, codec); return
        except Exception as e: print("  no:", codec, str(e)[:90])
h264 = [("libx264", {"crf": "23"}), ("h264_nvenc", {}), ("h264_mf", {}), ("libopenh264", {})]
vp9 = [("libvpx-vp9", {"cpu-used": "8", "deadline": "realtime", "crf": "35", "b": "0"})]
intento("h264-30.mp4", h264, 30, 8, 1920, 1080, 250)
intento("h264-24.mp4", h264, 24, 8, 1920, 1080, 48)
intento("vp9-30.webm", vp9, 30, 8, 1920, 1080, 128)
