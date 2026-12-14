import sys
sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from playwright.sync_api import sync_playwright
from em_flow import *

BASE="/home/ubuntu/battery_phd/thesis"
UP=[("6", f"{BASE}/dist/submissions/P02_IJLCA_v34.docx"),
    ("1000000002", f"{BASE}/dist/P02_v3.4_support.zip")]

def goto_attach(pg):
    c=content(pg)
    c.query_selector("a:has-text('Incomplete Submissions')").click(); pg.wait_for_timeout(4000)
    c=content(pg); c.eval_on_selector("a[href*='submit_revision.asp']","e=>e.click()"); pg.wait_for_timeout(8000)
    c=content(pg)
    if c.query_selector("#proceedButton"):
        c.eval_on_selector("#proceedButton","e=>e.click()"); pg.wait_for_timeout(9000)
    return content(pg)

with sync_playwright() as p:
    ctx,pg=session(p)
    print("LOGIN",login(pg))
    c=goto_attach(pg)
    for val,path in UP:
        name=path.split("/")[-1]
        try:
            with pg.expect_file_chooser(timeout=20000) as fc:
                c.eval_on_selector("#btnChooseFiles","e=>e.click()")
            fc.value.set_files(path)
            pg.wait_for_timeout(4000)
            c=content(pg)
            print("panel visible:", c.eval_on_selector("#metadisplay","e=>e.style.display"))
            c.select_option("#ddSubmissionItemType", value=val)
            pg.wait_for_timeout(800)
            c.eval_on_selector("#btnSubmit","e=>e.click()")
            pg.wait_for_timeout(22000)
            c=content(pg)
            print(name,"listed:", name in c.inner_text("body"))
        except Exception as e:
            print("ERR",name,str(e)[:200]); c=content(pg)
    print("TAIL",c.inner_text("body")[-600:].replace("\n"," | "))
    ctx.close()
