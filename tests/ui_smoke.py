import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def check_layout(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), 'Horizontal overflow'

def run(page, base):
    page.goto(base+'/?demo=1',wait_until='networkidle')
    expect(page.locator('#place')).to_have_text('Muscat')
    expect(page.locator('#temperature')).to_have_text('29°')
    page.get_by_role('button',name='°F',exact=True).click()
    expect(page.locator('#temperature')).to_have_text('84°')
    expect(page.locator('.daily-row')).to_have_count(7)
    expect(page.locator('.hour-item')).to_have_count(6)
    fixture={'current':{'temperature_2m':30,'relative_humidity_2m':50,'apparent_temperature':32,'weather_code':0,'wind_speed_10m':8,'wind_direction_10m':90,'time':'2026-06-12T12:00'},'hourly':{'time':[f'2026-06-12T{h:02d}:00' for h in range(24)],'temperature_2m':[28+h/10 for h in range(24)]},'daily':{'time':[f'2026-06-{d:02d}' for d in range(12,19)],'temperature_2m_max':[31]*7,'temperature_2m_min':[25]*7,'weather_code':[0]*7},'timezone':'Asia/Muscat'}
    page.route('https://geocoding-api.open-meteo.com/**',lambda route:route.fulfill(json={'results':[{'name':'Fixture Bay','latitude':23.5,'longitude':58.4,'country':'Test country'}]}))
    page.route('https://api.open-meteo.com/**',lambda route:route.fulfill(json=fixture))
    page.locator('#city').fill('Fixture Bay')
    page.get_by_role('button',name='Find city').click()
    expect(page.locator('#place')).to_have_text('Fixture Bay')
    expect(page.locator('#temperature')).to_have_text('86°')
    expect(page.locator('#status')).to_contain_text('Live forecast')
    page.unroute('https://geocoding-api.open-meteo.com/**')
    page.route('https://geocoding-api.open-meteo.com/**',lambda route:route.fulfill(json={'results':[]}))
    page.locator('#city').fill('unknown-city')
    page.get_by_role('button',name='Find city').click()
    expect(page.locator('#status')).to_contain_text('No matching city')
    page.get_by_role('button',name='Explore a sample forecast').click()
    expect(page.locator('#status')).to_contain_text('Sample forecast')
    for width in [360,390,768,1440]:
        page.set_viewport_size({'width':width,'height':900});check_layout(page)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium'), headless=True, args=['--no-sandbox'])
        page = browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]
        page.on('pageerror', lambda error: errors.append(str(error)))
        run(page, os.environ.get('BASE_URL', 'http://127.0.0.1:8771'))
        assert not errors, errors
        browser.close()

if __name__ == '__main__':
    main()
