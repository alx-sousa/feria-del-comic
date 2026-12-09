"""Comprueba rutas locales, identificadores y analítica con la biblioteca estándar."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DRIVE_URL = 'https://drive.google.com/drive/folders/1FUyXyXaRe45DW-03hWCV_Yq970h6uXrg'
CLOUDFLARE_BEACON = 'https://static.cloudflareinsights.com/beacon.min.js'


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.refs = []
        self.issues = []
        self.drive_links = 0
        self.analytics_beacons = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'script' and attrs.get('src') == CLOUDFLARE_BEACON:
            self.analytics_beacons.append(attrs)
            return
        if 'id' in attrs:
            self.ids[attrs['id']] += 1
        for attr in ('href', 'src'):
            if attr not in attrs:
                continue
            if tag == 'a' and attr == 'href' and attrs[attr] == DRIVE_URL:
                self.drive_links += 1
            else:
                self.refs.append(attrs[attr])
        if 'srcset' in attrs:
            self.refs.extend(item.strip().split()[0] for item in attrs['srcset'].split(','))
        if 'aria-controls' in attrs:
            self.refs.append('#' + attrs['aria-controls'])
        if tag == 'img' and not {'alt', 'width', 'height'} <= attrs.keys():
            self.issues.append(f'Imagen sin alt o dimensiones: {attrs.get("src")}')
        if 'style' in attrs or tag == 'style' or (tag == 'script' and 'src' not in attrs):
            self.issues.append(f'CSS o JavaScript dentro de HTML: {self.getpos()}')


def check():
    parser = SiteParser()
    parser.feed((ROOT / 'index.html').read_text(encoding='utf-8'))
    paths = {path.relative_to(ROOT).as_posix() for path in (ROOT / 'assets').rglob('*') if path.is_file()}
    paths.update(path.name for path in ROOT.iterdir() if path.is_file())
    errors = list(parser.issues)
    if len(parser.analytics_beacons) != 1:
        errors.append(f'Se esperaba un único beacon de Cloudflare, hay {len(parser.analytics_beacons)}.')
    else:
        beacon = parser.analytics_beacons[0]
        if beacon.get('type') != 'module':
            errors.append('El beacon de Cloudflare debe cargarse como módulo.')
        try:
            config = json.loads(beacon.get('data-cf-beacon', ''))
        except (TypeError, json.JSONDecodeError):
            errors.append('La configuración data-cf-beacon no contiene JSON válido.')
        else:
            if not isinstance(config, dict) or not isinstance(config.get('token'), str) or not config['token'].strip():
                errors.append('La configuración data-cf-beacon debe incluir un token no vacío.')
    if parser.drive_links != 4:
        errors.append(f'Se esperaban cuatro accesos a Drive, hay {parser.drive_links}.')
    errors.extend(f'ID duplicado: {name}' for name, count in parser.ids.items() if count > 1)
    for ref in parser.refs:
        url = urlsplit(ref)
        if url.netloc or url.scheme or url.path.startswith('/') or not ref or ref == '#':
            errors.append(f'Ruta no soportada o vacía: {ref}')
        elif url.path and unquote(url.path) not in paths:
            errors.append(f'No existe el recurso: {ref}')
        elif url.fragment and unquote(url.fragment) not in parser.ids:
            errors.append(f'Fragmento inexistente: {ref}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'{len(parser.refs)} referencias locales, {parser.drive_links} accesos a Drive '
          f'y {len(parser.ids)} IDs válidos.')


if __name__ == '__main__':
    check()
