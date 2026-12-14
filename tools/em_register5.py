import sys; sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from em_jlca import *

CLASSES=["Uncertainties in LCA","Carbon footprinting","Data availability, data quality","Policies and support in relation to LCA"]
KWS=["life cycle assessment","lithium-ion battery","carbon footprint","uncertainty"]

with sync_playwright() as p:
    ctx,pg=session(p)
    pg.set_default_timeout(20000)
    pg.goto("https://www.editorialmanager.com/jlca/PreRegistration.aspx",timeout=60000,wait_until="domcontentloaded")
    dismiss(pg)
    pg.fill("#firstname","Armin"); pg.fill("#lastname","Kajevic"); pg.fill("#email_address","armin.kajevic@outlook.de")
    jsclick(pg,"#btnContinue"); pg.wait_for_timeout(6000); dismiss(pg)
    pg.fill("#username","arminkajevic"); pg.fill("#password","DaninAdi033#"); pg.fill("#password2","DaninAdi033#")
    pg.fill("#title","Mr"); pg.fill("#firstname","Armin"); pg.fill("#lastname","Kajevic"); pg.fill("#degree","MSc")
    pg.fill("#email_address","armin.kajevic@outlook.de"); pg.fill("#position","Independent Researcher")
    f=pg.locator("#Institution"); f.click(); f.fill(""); f.type("Technische Hochschule Ingolstadt", delay=90); pg.wait_for_timeout(3500)
    pg.click("#ui-id-4"); pg.wait_for_timeout(1500)
    print("INST:",pg.input_value("#Institution"),"ID:",pg.input_value("input[name='InstitutionID']"))
    pg.fill("#city","Ingolstadt"); pg.fill("#zip_or_postal_code","85049")
    pg.select_option("#country","GERMANY"); pg.check("input[name='reviewer'][value='0']")

    with ctx.expect_page(timeout=20000) as pi:
        jsclick(pg,"input[name='classifications']")
    pop=pi.value; pop.wait_for_load_state("domcontentloaded"); pop.wait_for_timeout(2500)
    for label in CLASSES:
        row=pop.locator(f"xpath=//a[normalize-space(text())='{label}']/ancestor::div[@role='treeitem'][1]")
        row.locator("input[type='checkbox']").first.click(force=True); pop.wait_for_timeout(350)
    pop.eval_on_selector("input[name='SelectorControl$btnAdd']","e=>e.click()"); pop.wait_for_timeout(2500)
    pop.eval_on_selector("input[name='btnSubmit2']","e=>e.click()"); pg.wait_for_timeout(5000)
    print("CLASS:",pg.inner_text("#personalClassifications")[:200].replace("\n"," | "))

    with ctx.expect_page(timeout=20000) as pk:
        jsclick(pg,"input[name='keywords']")
    kp=pk.value; kp.wait_for_load_state("domcontentloaded"); kp.wait_for_timeout(1500)
    for kw in KWS:
        kp.fill("#theKeyword",kw); kp.eval_on_selector("#addKeyword","e=>e.click()"); kp.wait_for_timeout(1600)
    try: kp.eval_on_selector("input[value='Close']","e=>e.click()")
    except Exception: pass
    pg.wait_for_timeout(4000)
    print("KW:",pg.inner_text("#personalKeywords")[:150].replace("\n"," | "))
    pg.evaluate("$(document).off('click','#submitButton');")
    pg.click("#submitButton"); pg.wait_for_timeout(15000)
    print("URL",pg.url)
    print("HEAD:",pg.inner_text("body")[:500].replace("\n"," | "))
    pg.screenshot(path="/home/ubuntu/battery_phd/thesis/dist/em_registration_final.png",full_page=True)
    ctx.close()
