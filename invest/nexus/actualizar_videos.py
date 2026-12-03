#!/usr/bin/env python3
"""
Lee los últimos videos del canal de YouTube de Invest Córdoba y los guarda en
invest/nexus/videos.json, que es lo que muestra la sección Invest Nexus de la web.
Lo corre GitHub todos los días (ver .github/workflows/nexus.yml).
Si algo falla, no toca el archivo que ya existe.
"""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

CANAL_ID = 'UC0-WpTbz3WAIkbD50JJD9PQ'          # canal @InvestCordoba
CANAL_URL = 'https://www.youtube.com/@InvestCordoba'
FEED = 'https://www.youtube.com/feeds/videos.xml?channel_id=' + CANAL_ID
# Si el canal publica otras cosas además de Invest Nexus, poné acá una palabra que
# aparezca en el título de las entrevistas (por ejemplo 'Nexus'). Vacío = todos los videos.
FILTRO = ''
MAXIMO = 9
SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'videos.json')
NS = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015',
      'media': 'http://search.yahoo.com/mrss/'}


def main():
    pedido = urllib.request.Request(FEED, headers={'User-Agent': 'Mozilla/5.0 invest-nexus-cordoba-acelera'})
    try:
        xml = urllib.request.urlopen(pedido, timeout=60).read()
        raiz = ET.fromstring(xml)
    except Exception as e:
        print('No pude leer el canal, dejo videos.json como estaba:', e)
        return 0

    videos = []
    for e in raiz.findall('a:entry', NS):
        vid = e.findtext('yt:videoId', '', NS)
        titulo = (e.findtext('a:title', '', NS) or '').strip()
        enlace = e.find('a:link', NS)
        href = enlace.get('href', '') if enlace is not None else ''
        if not vid or '/shorts/' in href:
            continue  # los Shorts no van en la vitrina
        if FILTRO and FILTRO.lower() not in titulo.lower():
            continue
        desc = e.findtext('media:group/media:description', '', NS) or ''
        primera = next((l.strip() for l in desc.splitlines() if l.strip()), '')
        videos.append({
            'id': vid,
            'titulo': titulo,
            'fecha': (e.findtext('a:published', '', NS) or '')[:10],
            'descripcion': primera[:220],
        })

    if not videos:
        print('El canal no devolvió videos. Dejo videos.json como estaba.')
        return 0

    datos = {
        'actualizado': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'canal': CANAL_URL,
        'videos': videos[:MAXIMO],
    }
    anterior = None
    if os.path.exists(SALIDA):
        try:
            anterior = json.load(open(SALIDA, encoding='utf-8')).get('videos')
        except Exception:
            pass
    if anterior == datos['videos']:
        print('Sin videos nuevos.')
        return 0
    with open(SALIDA, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    print('Guardados', len(datos['videos']), 'videos.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
