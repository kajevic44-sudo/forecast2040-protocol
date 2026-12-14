import sys; sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from em_jlca import *

CLASSES=["Uncertainties in LCA","Carbon footprinting","Data availability, data quality","Policies and support in relation to LCA"]
KWS=["life cycle assessment","lithium-ion battery","carbon footprint","uncertainty"]

with sync_playwright() as p:
    ctx,pg=session(p)
    pg.set_default_timeout(20000)
    pg.on("dialog", lambda d: d.accept())
    pg.goto("https://www.editorialmanager.com/jlca/PreRegistration.aspx",timeout=60000,wait_until="domcontentloaded")
    dismiss(pg)
    pg.fill("#firstname","Armin"); pg.fill("#lastname","Kajevic"); pg.fill("#email_address","armin.kajevic@outlook.de")
    jsclick(pg,"#btnContinue"); pg.wait_for_timeout(7000); dismiss(pg)

    pg.fill("#username","arminkajevic")
    pg.fill("#password","DaninAdi033#"); pg.fill("#password2","DaninAdi033#")
    pg.fill("#title","Mr"); pg.fill("#firstname","Armin"); pg.fill("#lastname","Kajevic")
    pg.fill("#degree","MSc"); pg.fill("#email_address","armin.kajevic@outlook.de")
    pg.fill("#position","Independent Researcher")
    pg.fill("#Institution","Technische Hochschule Ingolstadt"); pg.wait_for_timeout(2500)
    sugg=pg.query_selector_all(".igdd, .ui-autocomplete li, #Institution_ddl, li")
    print("suggestions",len(sugg))
    if sugg:
        try: sugg[0].click(); pg.wait_for_timeout(800); print("picked suggestion")
        except Exception as e: print("sugg click err",str(e)[:80])
    print("Institution value:",pg.input_value("#Institution"))
    pg.fill("#city","Ingolstadt"); pg.fill("#zip_or_postal_code","85049")
    pg.select_option("#country","GERMANY")
    pg.check("input[name='reviewer'][value='0']")

    with ctx.expect_page(timeout=20000) as pi:
        jsclick(pg,"input[name='classifications']")
    pop=pi.value; pop.wait_for_load_state("domcontentloaded"); pop.wait_for_timeout(2500)
    for label in CLASSES:
        row=pop.locator(f"xpath=//a[normalize-space(text())='{label}']/ancestor::div[@role='treeitem'][1]")
        row.locator("input[type='checkbox']").first.click(force=True); pop.wait_for_timeout(350)
    pop.eval_on_selector("input[name='SelectorControl$btnAdd']","e=>e.click()"); pop.wait_for_timeout(3000)
    pop.eval_on_selector("input[name='btnSubmit2']","e=>e.click()"); pg.wait_for_timeout(6000)
    print("CLASS:",pg.inner_text("#personalClassifications")[:250].replace("\n"," | "))

    with ctx.expect_page(timeout=20000) as pk:
        jsclick(pg,"input[name='keywords']")
    kp=pk.value; kp.wait_for_load_state("domcontentloaded"); kp.wait_for_timeout(1500)
    for kw in KWS:
        kp.fill("#theKeyword",kw); kp.eval_on_selector("#addKeyword","e=>e.click()"); kp.wait_for_timeout(1800)
    print("KW POP:",kp.inner_text("body")[:250].replace("\n"," | "))
    try: kp.eval_on_selector("input[value='Close']","e=>e.click()")
    except Exception as e: print("close err",str(e)[:80])
    pg.wait_for_timeout(5000)
    print("KW MAIN:",pg.inner_text("#personalKeywords")[:250].replace("\n"," | "))
    pg.screenshot(path="/home/ubuntu/battery_phd/thesis/dist/em_registration.png",full_page=True)
    jsclick(pg,"#submitButton"); pg.wait_for_timeout(4000)
    ok=pg.locator("button.ui-button:has-text('OK')").first
    print("OK visible",ok.is_visible())
    ok.click(); pg.wait_for_timeout(15000); dismiss(pg)
    print("FINAL URL",pg.url)
    print("FINAL:",pg.inner_text("body")[:900].replace("\n"," | "))
    pg.screenshot(path="/home/ubuntu/battery_phd/thesis/dist/em_registration_after.png",full_page=True)
    ctx.close()
