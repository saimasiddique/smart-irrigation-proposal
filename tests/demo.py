from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_BIN'))
    page=b.new_page()
    page.clock.install()
    page.goto((Path(__file__).resolve().parents[1]/'Irrigation-Demo.html').as_uri())
    val=lambda:page.locator('#stats').inner_text()
    assert val().startswith('2 of 6')
    page.click('#rain')
    assert val().startswith('0 of 6')
    page.click('#reset')
    page.click('#b0')
    page.clock.fast_forward(12000)
    page.clock.run_for(12500)
    assert val().startswith('1 of 6')
    page.clock.run_for(50000)
    assert val().startswith('0 of 6')
    page.click('#reset')
    page.locator('#p00').press('End')
    assert val().startswith('1 of 6')
    for w in [390,1280]:
        page.set_viewport_size({'width':w,'height':850})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    print('Dashboard interactions and widths passed')
    b.close()
