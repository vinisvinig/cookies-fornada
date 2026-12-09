"""Gera index.html autossuficiente (fontes em base64) a partir de src/index.src.html."""
import base64, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent.parent
html = (root / "index.src.html").read_text(encoding="utf-8")
assets = {"bagel": "bagel.woff2", "figtree": "figtree.woff2"}
def uri(k):
    return "data:font/woff2;base64," + base64.b64encode((root / "assets" / assets[k]).read_bytes()).decode()
html = re.sub(r"\{\{(\w+)\}\}", lambda m: uri(m.group(1)), html)
assert "—" not in html, "travessão no texto"
(out / "index.html").write_text(html, encoding="utf-8")
print("ok", len(html) // 1024, "KB")
