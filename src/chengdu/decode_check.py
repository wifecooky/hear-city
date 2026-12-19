from pathlib import Path
import json,subprocess as sp,numpy as np
p=Path('build/master.mp4')
a=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(p),'-an','-vf','scale=90:160:flags=area,format=gray','-f','rawvideo','-'])
g=np.frombuffer(a,np.uint8).reshape((-1,160,90)); assert len(g)==4032
d=np.abs(np.diff(g.astype(np.int16),axis=0)).mean(axis=(1,2))
report={}
for x,y in [(0,10),(10,16),(16,23),(23,28),(28,32),(32,37),(37,42),(42,46),(46,51),(51,55),(55,58.625),(58.625,61.28),(61.28,64.98),(64.98,69),(69,74),(74,84)]:
    k=int(x*48);v=d[k:int(y*48)-1]
    j=int(v.argmax());report[x]={'peak':round(float(v.max()),2),'time':round((k+j+1)/48,3),'zero':int((v==0).sum())}
print(report);Path('proof/decoded_motion.json').write_text(json.dumps(report,indent=2))
