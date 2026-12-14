import sys, time
sys.path.insert(0,"/home/ubuntu/battery_phd/thesis/tools")
from em_jlca import session, dismiss, jsclick

def content(pg):
    for f in pg.frames:
        if f.name=="content":
            return f
    return None

def login(pg, user="arminkajevic", pw="DaninAdi033#"):
    pg.goto("https://www.editorialmanager.com/jlca/default.aspx", timeout=60000, wait_until="domcontentloaded")
    dismiss(pg)
    fr=None
    for _ in range(20):
        for f in pg.frames:
            try:
                el=f.query_selector("input[name='username']")
                if el and el.is_visible(): fr=f; break
            except Exception: pass
        if fr: break
        pg.wait_for_timeout(1000)
    if fr is None:
        c=content(pg)
        if c and "Author Main Menu" in c.inner_text("body"): return True
        return False
    fr.fill("input[name='username']", user); fr.fill("input[name='password']", pw)
    fr.press("input[name='password']","Enter")
    for _ in range(20):
        pg.wait_for_timeout(1500)
        c=content(pg)
        try:
            t=c.inner_text("body") if c else ""
        except Exception:
            t=""
        if "Author Main Menu" in t or "Submit New Manuscript" in t:
            return True
    return False

def dump(c, n=2000, tag=""):
    print("=== ",tag, c.url)
    print(c.inner_text("body")[:n])
    print("INPUTS", [(i.get_attribute("name"), i.get_attribute("type"), i.get_attribute("value")) for i in c.query_selector_all("input") if i.get_attribute("type") not in ("hidden",)][:25])
    print("SELECTS", [(s.get_attribute("name"), s.get_attribute("id")) for s in c.query_selector_all("select")])
    print("LINKS", [(a.inner_text()[:30], a.get_attribute("href")) for a in c.query_selector_all("a")][:25])

def click_text(c, text):
    return c.evaluate("""(t) => {
      const els=[...document.querySelectorAll('input,button,a,span,div')];
      const hit=els.find(e => ((e.value||e.innerText||'').trim()===t) && e.offsetParent!==null);
      if(hit){hit.click(); return true;}
      return false;
    }""", text)
