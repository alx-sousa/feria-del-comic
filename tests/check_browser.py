"""Prueba las interacciones sobre HTTP y bajo la subruta de GitHub Pages."""
from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

from check_site import DRIVE_URL


ROOT = Path(__file__).resolve().parents[1]
PREFIX = '/feria-del-comic/'
MOBILE = {'width': 390, 'height': 844}


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if urlsplit(path).path.startswith(PREFIX):
            return super().translate_path(path[len(PREFIX) - 1:])
        return str(ROOT / '.ruta-no-publicada')

    def log_message(self, format, *args):
        if len(args) > 1 and str(args[1]) == '404':
            print('HTTP 404:', self.path)


def stub_analytics(page):
    # Evita enviar telemetría desde las pruebas automatizadas.
    page.route(
        'https://static.cloudflareinsights.com/beacon.min.js',
        lambda route: route.fulfill(status=200, content_type='application/javascript', body=''),
    )


def loaded(page):
    for image in page.locator('main img').all():
        if image.is_visible():
            image.scroll_into_view_if_needed()
            expect(image).to_have_js_property('complete', True)
            assert image.evaluate('image => image.naturalWidth > 0'), image.get_attribute('src')


def audit(page, axe_path):
    if axe_path is None:
        return
    page.add_script_tag(path=str(axe_path))
    violations = page.evaluate('''async () => {
      const results = await axe.run({ runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } });
      return results.violations.map(rule => [rule.id, rule.nodes.map(node => node.target)]);
    }''')
    assert not violations, violations


def run(browser, url, axe_path):
    page = browser.new_page(viewport={'width': 1440, 'height': 900}, reduced_motion='reduce')
    stub_analytics(page)
    problems = []

    def observe(tab):
        def record_console(message):
            if message.type != 'error':
                return
            # Al abrir un PNG suelto, Chromium busca un favicon en el host.
            if (urlsplit(tab.url).path.endswith('.png')
                    and urlsplit(message.location['url']).path == '/favicon.ico'):
                return
            problems.append((message.text, message.location, tab.url))

        tab.on('console', record_console)
        tab.on('pageerror', lambda error: problems.append(str(error)))
        # Chromium cancela candidatos de srcset al cambiar de ancho o página.
        tab.on(
            'requestfailed',
            lambda request: problems.append(f'{request.failure} {request.url}')
            if request.failure != 'net::ERR_ABORTED' else None,
        )
        tab.on('response', lambda response: problems.append(f'{response.status} {response.url}') if response.status >= 400 else None)

    observe(page)
    for width in (320, 390, 768, 1024, 1440):
        page.set_viewport_size({'width': width, 'height': 840})
        response = page.goto(url)
        assert response.ok
        expect(page.locator('script[src="https://static.cloudflareinsights.com/beacon.min.js"]')).to_have_count(1)
        assert page.evaluate('document.documentElement.scrollWidth === window.innerWidth'), width
        expect(page.get_by_role('heading', level=1)).to_have_text('Feria del Cómic')
        loaded(page)
        assert page.locator('.hero-art img').evaluate('image => image.currentSrc.endsWith(".webp")')
    print('Recursos y diseño adaptable en 320, 390, 768, 1024 y 1440 px.')

    page.goto(url)
    page.keyboard.press('Tab')
    skip = page.get_by_role('link', name='Saltar al contenido')
    expect(skip).to_be_focused()
    page.keyboard.press('Enter')
    expect(page.locator('main')).to_be_focused()
    page.locator('summary').click()
    assert page.locator('.poster img').is_visible()
    loaded(page)

    cards = page.locator('.gallery-card:visible')
    filters = page.get_by_role('group', name='Filtrar galería por grupo')
    status = page.get_by_role('status')
    expect(cards).to_have_count(3)
    expect(status).to_have_text('3 láminas')
    for letter in 'CDE':
        group = filters.get_by_role('button', name=f'3.º {letter}')
        group.click()
        expect(group).to_have_attribute('aria-pressed', 'true')
        expect(cards).to_have_count(1)
        expect(status).to_have_text('1 lámina')
        expect(cards.first.get_by_role('heading')).to_have_text(f'3.º {letter}')
        expect(cards.first.get_by_role('link', name='Ver cómics en Google Drive', exact=False)).to_have_attribute('href', DRIVE_URL)

    lightbox = page.get_by_role('dialog')
    opener = cards.first.get_by_role('link', name='Ampliar lámina', exact=False)
    opener.focus()
    page.keyboard.press('Enter')
    expect(lightbox).to_be_visible()
    expect(lightbox.get_by_role('heading')).to_have_text('Personajes del grupo 3.º E')
    expect(lightbox.get_by_role('button', name='Cerrar', exact=False)).to_be_focused()
    expect(lightbox.get_by_role('button', name='Siguiente', exact=False)).to_have_count(0)
    original = lightbox.get_by_role('link', name='Abrir original', exact=False)
    assert page.request.get(original.get_attribute('href')).ok
    page.keyboard.press('Escape')
    expect(lightbox).to_be_hidden()
    expect(opener).to_be_focused()

    filters.get_by_role('button', name='Todos').click()
    cards.first.get_by_role('link', name='Ampliar lámina', exact=False).click()
    page.keyboard.press('ArrowRight')
    expect(lightbox.get_by_role('heading')).to_have_text('Personajes del grupo 3.º D')
    expect(lightbox.locator('img')).to_have_js_property('complete', True)
    assert lightbox.locator('img').evaluate('image => image.naturalWidth > 0')
    audit(page, axe_path)
    lightbox.get_by_role('button', name='Siguiente', exact=False).click()
    expect(lightbox.get_by_role('heading')).to_have_text('Personajes del grupo 3.º E')
    lightbox.get_by_role('button', name='Cerrar', exact=False).click()
    expect(lightbox).to_be_hidden()
    expect(cards.first.get_by_role('link', name='Ampliar lámina', exact=False)).to_be_focused()
    drive_link = page.locator('#comics').get_by_role('link', name='Abrir cómics en Google Drive', exact=False)
    expect(drive_link).to_have_attribute('href', DRIVE_URL)
    expect(page.get_by_text('Acceso a las historietas pendiente', exact=False)).to_have_count(0)
    # Verifica la navegación sin depender de un servicio externo en el CI.
    page.route(DRIVE_URL, lambda route: route.fulfill(body='Carpeta de cómics'))
    drive_link.click()
    expect(page).to_have_url(DRIVE_URL)
    page.go_back()
    assert page.evaluate('getComputedStyle(document.documentElement).scrollBehavior') == 'auto'
    assert page.locator('.gallery-link').first.evaluate('el => getComputedStyle(el).transitionDuration') == '0s'
    audit(page, axe_path)
    print('Galería, cartel, exposición, teclado, foco y movimiento reducido verificados.')

    mobile = browser.new_page(viewport=MOBILE, is_mobile=True, has_touch=True, reduced_motion='reduce')
    stub_analytics(mobile)
    observe(mobile)
    mobile.goto(url)
    menu = mobile.get_by_role('button', name='Menú')
    links = mobile.locator('.nav-links')
    expect(links).to_be_hidden()
    menu.tap()
    expect(menu).to_have_attribute('aria-expanded', 'true')
    mobile.keyboard.press('Escape')
    expect(menu).to_be_focused()
    expect(links).to_be_hidden()
    menu.tap()
    links.get_by_role('link', name='Galería').tap()
    expect(mobile).to_have_url(url + '#galeria')
    expect(links).to_be_hidden()
    expect(mobile.locator('#galeria')).to_be_focused()
    audit(mobile, axe_path)

    fallback = browser.new_page(viewport=MOBILE, java_script_enabled=False)
    stub_analytics(fallback)
    observe(fallback)
    fallback.goto(url)
    expect(fallback.get_by_role('navigation').get_by_role('link', name='Galería')).to_be_visible()
    expect(fallback.locator('.gallery-card:visible')).to_have_count(3)
    expect(fallback.locator('.gallery-link').first).to_have_attribute('href', DRIVE_URL)
    fallback.locator('.gallery-zoom').first.click()
    expect(fallback).to_have_url(url + 'assets/personajes-3ro-c.png')
    assert not problems, problems
    print('Menú táctil, alternativas sin JavaScript y consola sin errores.')
    if axe_path:
        print('Axe WCAG 2.0 y 2.1 A/AA sin infracciones detectadas en página y visor.')


def main():
    parser = ArgumentParser()
    parser.add_argument('--browser', type=Path)
    parser.add_argument('--axe', type=Path)
    args = parser.parse_args()

    handler = partial(Handler, directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=args.browser)
                try:
                    run(browser, f'http://127.0.0.1:{server.server_port}{PREFIX}', args.axe)
                finally:
                    browser.close()
        finally:
            server.shutdown()
            thread.join()


if __name__ == '__main__':
    main()
