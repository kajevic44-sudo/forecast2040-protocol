import sys; sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from em_jlca import *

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
    pg.fill("#position","Independent Researcher"); pg.fill("#Institution","Independent Researcher")
    pg.fill("#city","Ingolstadt"); pg.fill("#zip_or_postal_code","85049")
    pg.select_option("#country","GERMANY")
    pg.check("input[name='reviewer'][value='0']")

    with ctx.expect_page(timeout=20000) as pi:
        jsclick(pg,"input[name='classifications']")
    pop=pi.value; pop.wait_for_load_state("domcontentloaded"); pop.wait_for_timeout(2500)
    pop.on("dialog", lambda d: d.accept())
    for label in ["Uncertainties in LCA","Carbon footprinting","Data availability, data quality","Policies and support in relation to LCA"]:
        row=pop.locator(f"xpath=//a[normalize-space(text())='{label}']/ancestor::div[@role='treeitem'][1]")
        row.locator("input[type='checkbox']").first.click(force=True)
        pop.wait_for_timeout(400)
    pop.eval_on_selector("input[name='SelectorControl$btnAdd']","e=>e.click()"); pop.wait_for_timeout(3000)
    body=pop.inner_text("body")
    i=body.find("Selected Classifications")
    print("RIGHT PANE:", body[i:i+400].replace("\n"," | "))
    pop.eval_on_selector("input[name='btnSubmit2']","e=>e.click()")
    pg.wait_for_timeout(6000)
    print("pop closed?",pop.is_closed())
    print("MAIN CLASS:",pg.inner_text("#personalClassifications")[:300].replace("\n"," | "))

    with ctx.expect_page(timeout=20000) as pk:
        jsclick(pg,"input[name='keywords']")
    kp=pk.value; kp.wait_for_load_state("domcontentloaded"); kp.wait_for_timeout(1500)
    kp.on("dialog", lambda d: d.accept())
    for kw in ["life cycle assessment","lithium-ion battery","carbon footprint","uncertainty"]:
        kp.fill("#theKeyword",kw); kp.eval_on_selector("#addKeyword","e=>e.click()"); kp.wait_for_timeout(1800)
    try: kp.eval_on_selector("input[value='Close']","e=>e.click()")
    except Exception as e: print("kw close",e)
    pg.wait_for_timeout(3000)
    try: pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(2500)
    except Exception: pass
    dismiss(pg)
    print("MAIN KW:",pg.inner_text("#personalKeywords")[:200].replace("\n"," | "))

    jsclick(pg,"#submitButton"); pg.wait_for_timeout(12000); dismiss(pg)
    print("FINAL URL",pg.url)
    print("FINAL TEXT",pg.inner_text("body")[:1200].replace("\n"," | "))
    pg.screenshot(path="/home/ubuntu/battery_phd/thesis/dist/em_registration_after.png", full_page=True)
    ctx.close()
