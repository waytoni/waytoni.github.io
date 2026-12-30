"""Replace the Font-Awesome house icon (&#xf015;) with the site favicon image
in the navigation templates and in every generated HTML page."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ('<img src="/images/favicon_io_261229/favicon-32x32.png" alt="Home" '
       'width="24" height="24" style="vertical-align: middle;">')

# Matches <i ... class="fa" ...> &#xf015; </i> (also prettified / raw-char variants)
PATTERN = re.compile(r'<i\b[^>]*class="fa"[^>]*>\s*(?:&#xf015;|\uf015)\s*</i>', re.IGNORECASE)

files = subprocess.run(["git", "grep", "-l", "-z", "-e", "&#xf015;", "-e", "\uf015"],
                       cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
updated, skipped = 0, []
for rel in filter(None, files.split("\0")):
    path = ROOT / rel
    if path.suffix.lower() != ".html":
        continue
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    new_text, n = PATTERN.subn(IMG, text)
    if n:
        path.write_bytes(new_text.encode("utf-8"))
        updated += 1
    else:
        skipped.append(rel)

print(f"Updated {updated} files")
for s in skipped:
    print("  not matched:", s.encode("ascii", "backslashreplace").decode())
