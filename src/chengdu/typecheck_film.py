"""Run the actual caption calls with their chosen fonts, including prop lettering."""
import sys,json
from pathlib import Path
from render import surface
import ink
import skia as sk

def run(fonts):
    buf,surf=surface(216,384,.24,fonts)
    seen={}
    original=ink.text
    def inspect(words,x,y,size,color,center=False,alpha=1,brush=False,limit=None):
        f=ink.fonts['brush' if brush else 'text']
        if alpha>.001:
            ft=sk.Font(f,size)
            bucket=seen.setdefault(f.getFamilyName(),{})
            if words not in bucket:
                bucket[words]=[c for c in words if not ft.unicharToGlyph(ord(c))]
        return original(words,x,y,size,color,center,alpha,brush,limit)
    ink.text=inspect
    import art
    plan=json.loads(Path('film.json').read_text())
    for t in [2.47,4.69,6.87,8.05,13.18,19.75,23.36,25.74,27.28,30.84,34.56,
              39.19,44.2,47.61,49.14,52.42,56.65,58.8,60.24,63.52,66.59,68.32,
              72.,75.25,79.04]:
        with ink.move():art.draw_portrait(plan,{},0,t)
    surf.getCanvas().flush()
    Path('proof/glyphs.json').write_text(json.dumps(seen,ensure_ascii=False,indent=2))
    for k,rows in seen.items():
        print(k,' '.join(rows.keys()))
        assert all(not c for c in rows.values()),rows

if __name__=='__main__':run(Path(sys.argv[1]))
