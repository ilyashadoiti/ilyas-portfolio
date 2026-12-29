"""Local-only, repeatable smoke tests and screenshots for the production bundle."""
import os, threading, pathlib, http.server, sys, shutil
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'tests'/'preview'
OUT.mkdir(parents=True,exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),lambda *args,**kwargs: Quiet(*args,directory=str(ROOT/'dist'),**kwargs))
threading.Thread(target=server.serve_forever,daemon=True).start()
URL=f'http://127.0.0.1:{server.server_address[1]}/'
routes=['home','restaurant','shop','property','salon','erp','creative']
with sync_playwright() as p:
    local=os.environ.get("CHROMIUM_PATH") or next((p for p in [shutil.which("chromium"),shutil.which("google-chrome")] if p and os.path.isfile(p)),None)
    browser=p.chromium.launch(executable_path=local,headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--single-process','--no-zygote']) if local else p.chromium.launch(headless=True)
    errors=[]
    page=browser.new_page(viewport={'width':1440,'height':1000}, device_scale_factor=1)
    page.on('pageerror',lambda err: errors.append(str(err)))
    def go(route):
        page.goto(URL+'#'+route,wait_until='networkidle')
        page.locator('h1').wait_for()
    def check_overflow(p,name):
        result=p.evaluate("({scroll:document.documentElement.scrollWidth, client:document.documentElement.clientWidth})")
        assert result['scroll'] <= result['client'] +2, f'{name} horizontal overflow: {result}'
    go('home')
    assert page.locator('.project-card').count()==6
    page.get_by_role('button',name='Switch language').click()
    assert 'Des expériences' in page.locator('h1').inner_text()
    page.get_by_role('button',name='Switch language').click()
    page.get_by_role('link',name='Open Maison Safran demo').click()
    page.get_by_role('heading',name='Explore the menu').wait_for()
    page.get_by_role('button',name='Mains',exact=True).click()
    assert page.locator('.menu-card').count()==2
    page.locator('.menu-card').first.get_by_role('button',name='Add +').click()
    page.get_by_role('button',name='Add Saffron vegetable tagine').click()
    assert '150' in page.locator('.basket-total').inner_text()
    page.get_by_role('button',name='Preview order').click()
    assert '2 items' in page.get_by_role('status').inner_text()
    page.get_by_role('button',name='Remove Saffron vegetable tagine').click()
    assert '75' in page.locator('.basket-total').inner_text()
    print('PASS restaurant category filter, quantities, totals and local order preview')
    go('shop')
    page.get_by_role('searchbox',name='Search products').fill('utility')
    assert page.locator('.product-card').count()==1
    page.get_by_role('button',name='Add +').click()
    assert '379' in page.locator('.basket-total').inner_text()
    page.get_by_role('button',name='Preview checkout').click()
    assert 'No request sent' in page.get_by_role('status').inner_text()
    print('PASS commerce search, cart and checkout preview')
    go('property')
    page.get_by_label('City',exact=True).select_option('Oujda')
    page.get_by_label('Maximum budget').select_option('600000')
    assert page.locator('.property-card').count()==1
    page.get_by_role('button',name='Explore inquiry').click()
    page.get_by_role('button',name='Prepare viewing request').click()
    assert 'Courtyard apartment' in page.get_by_role('status').inner_text()
    page.get_by_role('button',name='Reset filters').click()
    assert page.locator('.property-card').count()==6
    print('PASS property city/budget filters and inquiry preview')
    go('salon')
    page.get_by_role('button',name='Classic manicure').click()
    page.locator('.day-grid button').nth(2).click()
    page.get_by_role('button',name='14:00',exact=True).click()
    page.get_by_role('button',name='Preview booking').click()
    assert 'Classic manicure' in page.get_by_role('status').inner_text()
    assert '14:00' in page.get_by_role('status').inner_text()
    print('PASS booking service/date/time selection')
    go('erp')
    page.get_by_role('button',name='Low stock',exact=True).click()
    assert page.locator('tbody tr').count()==2
    page.get_by_role('button',name='Add Studio Notebook stock').click()
    assert page.locator('tbody tr').count()==1
    page.get_by_role('button',name='All',exact=True).click()
    page.get_by_role('searchbox',name='Find product').fill('Classic')
    assert page.locator('tbody tr').count()==1
    page.locator('tbody tr').get_by_role('button',name='Add',exact=True).click()
    page.get_by_role('button',name='Preview invoice').click()
    assert 'No invoice issued' in page.get_by_role('status').inner_text()
    assert '129' in page.locator('.basket-total').inner_text()
    print('PASS stock movement, recalculated filters, draft invoice')
    go('creative')
    page.get_by_role('button',name='Web design',exact=True).click()
    assert page.locator('.creative-card').count()==2
    page.get_by_label('Service',exact=True).select_option('Web design')
    page.get_by_label('What would you like to create?').fill('Create a clean digital menu.')
    page.get_by_role('button',name='Create brief preview').click()
    assert 'Create a clean digital menu.' in page.get_by_role('status').inner_text()
    print('PASS creative category and local brief')
    for route in routes:
        go(route)
        check_overflow(page,route+' desktop')
        page.screenshot(path=str(OUT/f'{route}-desktop.png'),full_page=True,animations='disabled')
    phone=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
    phone.on('pageerror',lambda err: errors.append(str(err)))
    for route in routes:
        phone.goto(URL+'#'+route,wait_until='networkidle')
        phone.locator('h1').wait_for()
        check_overflow(phone,route+' mobile')
        phone.screenshot(path=str(OUT/f'{route}-mobile.png'),full_page=True,animations='disabled')
    assert not errors, errors
    print('PASS 7 desktop + 7 mobile routes; no document overflow or JS errors')
    browser.close()
server.shutdown()
