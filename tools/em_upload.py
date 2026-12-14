import sys, os
sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from playwright.sync_api import sync_playwright
from em_flow import *

BASE="/home/ubuntu/battery_phd/thesis"
FILES=[("Manuscript", f"{BASE}/dist/submissions/P02_IJLCA_v34.docx"),
       ("Title Page", f"{BASE}/dist/submissions/P02_IJLCA_title_page.docx"),
       ("Cover Letter", f"{BASE}/dist/submissions/P02_IJLCA_cover_letter.pdf"),
       ("Supporting Data", f"{BASE}/dist/P02_v3.4_support.zip")]

def goto_attach(pg):
    c=content(pg)
    c.query_selector("a:has-text('Incomplete Submissions')").click(); pg.wait_for_timeout(4000)
    c=content(pg)
    c.eval_on_selector("a[href*='submit_revision.asp']","e=>e.click()"); pg.wait_for_timeout(8000)
    c=content(pg)
    if "Select Article Type" in c.inner_text("body"):
        try: c.select_option("#ddlArticleType","Original Paper")
        except Exception as e: print("type err",e)
        c.eval_on_selector("input[value='Proceed']","e=>e.click()"); pg.wait_for_timeout(8000)
        c=content(pg)
    return c

with sync_playwright() as p:
    ctx,pg=session(p)
    print("LOGIN",login(pg))
    c=goto_attach(pg)
    print("URL",c.url)
    opts=[(o.get_attribute("value"),o.inner_text().strip()) for o in c.query_selector_all("#ddSubmissionItemType option")]
    print("ITEMTYPES",opts)
    ctx.close()
