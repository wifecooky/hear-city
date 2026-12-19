import numpy as np,subprocess as sp,json
from pathlib import Path
g=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-ss','58','-t','9','-i','build/master.mp4','-vf','scale=180:320:flags=area,format=gray','-f','rawvideo','-']),np.uint8).reshape(-1,320,180)
dx=np.abs(np.diff(g.astype(np.int16),axis=0)).mean(axis=(1,2))
def n(i):return i+1+58*48
def check(i):return dict(frame=int(n(i)),sec=round(n(i)/48,4),mae=round(float(dx[i]),3))
jumps=[check(i) for i in np.argsort(-dx)[:9]]
edges=[check(round((t-58)*48)-1) for t in [58.625,59,61,61.58333,62.96,63.54167,63.604,65,66]]
print(jumps);print(edges);Path("proof/transition.json").write_text(json.dumps({'peak':jumps,'cuts':edges},indent=2))
