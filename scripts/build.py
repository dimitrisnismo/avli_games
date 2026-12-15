"""Φτιάχνει το public/index.html από το src/index.html.

Προσθέτει στο <head> τις γραμμές του src/head.html (noindex, εικονίδια, εγκατάσταση
στην οθόνη του κινητού) και στο τέλος το service worker για παιχνίδι χωρίς ίντερνετ
και την πρόταση του src/install.html να μπει το site στην αρχική οθόνη.
Για νέα έκδοση: αλλάζεις το src/index.html, τρέχεις αυτό το script και κάνεις commit
και το public/index.html. Το Cloudflare ανεβάζει τον φάκελο public/ όπως είναι.
"""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "src"
html = (src / "index.html").read_text(encoding="utf-8")
head = (src / "head.html").read_text(encoding="utf-8").strip()
install = (src / "install.html").read_text(encoding="utf-8").strip()


def before_body_end(page: str, snippet: str) -> str:
    """Βάζει το snippet ακριβώς πριν από το τελευταίο </body>."""
    i = page.rfind("</body>")
    if i < 0:
        raise SystemExit("Δεν βρέθηκε </body> στο src/index.html")
    return page[:i] + snippet + "\n" + page[i:]


html = re.sub(r'<meta name="robots"[^>]*>\s*', "", html)
html = html.replace("<head>", "<head>\n" + head, 1)
if "navigator.serviceWorker" not in html:
    html = before_body_end(html, '<script>if("serviceWorker" in navigator)addEventListener("load",'
                                 '()=>navigator.serviceWorker.register("/sw.js").catch(()=>{}));</script>')
if 'id="a2hs"' not in html:
    html = before_body_end(html, install)

out = root / "public" / "index.html"
out.write_text(html, encoding="utf-8")
print(f"OK: {out.relative_to(root)} ({len(html.encode('utf-8')):,} bytes)")
