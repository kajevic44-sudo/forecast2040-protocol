import sys, json
from playwright.sync_api import sync_playwright

PROFILE="/home/ubuntu/.em_jlca"

def session(p, headless=True):
    ctx=p.chromium.launch_persistent_context(PROFILE, executable_path="/usr/bin/chromium",
        headless=headless, args=["--no-sandbox"],
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
        viewport={"width":1400,"height":1000})
    pg=ctx.pages[0] if ctx.pages else ctx.new_page()
    return ctx, pg

def dismiss(pg):
    for sel in ["#onetrust-accept-btn-handler","button:has-text('Accept All')"]:
        try:
            if pg.locator(sel).count():
                pg.locator(sel).first.click(timeout=4000); pg.wait_for_timeout(800); break
        except Exception: pass
    try:
        pg.evaluate("""() => {
          const s = document.getElementById('onetrust-consent-sdk');
          if (s) s.remove();
          document.querySelectorAll('.onetrust-pc-dark-filter').forEach(e => e.remove());
          document.body.style.overflow = 'auto';
        }""")
        pg.wait_for_timeout(400)
    except Exception: pass

def jsclick(pg, selector):
    pg.eval_on_selector(selector, "e => e.click()")

def dump(pg, n=2500):
    print("PAGE", pg.url)
    for f in pg.frames:
        try:
            t=f.inner_text("body")
        except Exception: continue
        if not t.strip(): continue
        print("--- frame",f.name,f.url[:90])
        print(t[:n])
