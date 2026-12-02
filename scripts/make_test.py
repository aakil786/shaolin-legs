"""Make a test copy of the guide that drives the rooster stopwatch automatically."""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
probe = """<script>
const b=document.querySelector('.timer[data-mode=up]');
b.click();setTimeout(()=>b.click(),1200);
setTimeout(()=>b.click(),1500);setTimeout(()=>b.click(),2300);
</script></body>"""
dst.write_text(src.read_text(encoding="utf-8").replace("</body>", probe), encoding="utf-8")
