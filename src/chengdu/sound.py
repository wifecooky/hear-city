from pathlib import Path
import numpy as np, json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
fs=48000
rng=np.random.default_rng(351)
def time(d):return np.arange(round(d*fs))/fs
def band(t,l,h):
    y=sosfilt(butter(2,[l,h],btype='bandpass',fs=fs,output='sos'),rng.standard_normal(len(t)))
    return y/y.std()
def pulse(t,f,k,a=.00055,bend=0):
    return (1-np.exp(-t/a))*np.exp(-t/k)*np.sin(2*np.pi*f*(t+bend*.028*(1-np.exp(-t/.028))))
def add(x,y,at):
    i=round(at*fs);n=min(len(y),len(x)-i)
    if n>0:x[i:i+n]+=y[:n]
def write(name,y):
    y[:24]*=np.linspace(0,1,24);y[-1470:]*=np.linspace(1,0,1470)
    wavfile.write('audio/'+name+'.wav',fs,(y/max(abs(y))*.76).astype('<f4'))
def strike(t,f,length):
    return sum(a*pulse(t,f*b,length*d) for a,b,d in [(1,1,1),(.49,1.016,.75),(.25,1.824,.59),(.22,2.66,.36),(.25,.403,.13),(.06,4.52,.24)])+.23*band(t,700,5300)*np.exp(-t/.003)
def woodlike(t):
    return .6*band(t,710,4100)*np.exp(-t/.008)+1.3*pulse(t,418,.021)+.35*pulse(t,2754,.102)
t=time(1.85);write('china',strike(t,1550,.168)+pulse(t,702,.088)*1.16+woodlike(t))
write('tap',strike(t,1760,.055)+pulse(t,683,.038)*1.8+woodlike(t))
t=time(.56)
wood=sum(a*pulse(t,f,d,bend=.14) for f,a,d in [(196,.95,.043),(117,1.3,.051),(487,.79,.025),(638,.59,.017),(961,.26,.011)])+.65*band(t,120,1600)*np.exp(-t/.011)
write('wood',wood)
write('step',wood*.5+.32*band(t,75,520)*np.exp(-t/.066)+.09*band(t,1700,2850)*np.exp(-t/.041))
clack=wood*0
for u,v in [(0,1),(.035,.5),(.099,.76),(.128,1.1),(.150,.32)]:
    add(clack,v*(.58*wood+.7*band(t,650,5700)*np.exp(-t/.007)+pulse(t,rng.uniform(700,1300),.008)),u)
write('shutter',clack)
write('silk',np.sin(np.pi*t/.56)**2*(band(t,180,730)+.28*band(t,970,2900)))
t=time(1.58)
chair=np.zeros_like(t)
for a in [0,.19,.33,.46,.59,.78,.93]:
    add(chair,wood*rng.uniform(.07,.2),a+.16)
for u in [0,.11]:
    q=(t-.06-u).clip(0,.99)/.99
    f=179+185*q+28*np.sin(q*9)+np.sin(t*39)*8+u*400
    w=np.cumsum(2*np.pi*f/fs)
    env=np.sin(q*np.pi)**1.12*(.48+.24*np.sin(q*18)+.14*np.cos(q*43))
    add(chair,env*(.3*np.sin(w)+.16*np.sin(2.01*w)+.04*np.sin(3.02*w)+.43*band(t,115,402)+.14*band(t,550,1200)),0)
add(chair,wood*.59,1.17);add(chair,wood*.35,1.22);write('bamboo',chair)
t=time(1.39);bird=t*0
for at,f0,f1,d in [(0,2610,3890,.092),(.135,3530,2330,.13),(.54,2420,3540,.088),(.66,3540,2540,.128),(.88,3020,2650,.08)]:
    s=(t/d).clip(0,1);f=f0+(f1-f0)*s+140*np.sin(7*s)
    ph=np.cumsum(f)*2*np.pi/fs
    add(bird,np.sin(s*np.pi)**1.6*(np.sin(ph)+.12*np.sin(2*ph)),at)
write('sparrows',bird)
def water(d,pour):
    t=time(d);y=np.zeros_like(t)
    for i in range(int(d*(1160 if pour else 340))):
        u=rng.uniform(0,d)
        f=rng.uniform(420,2850)*(1 if pour else .56)*(.62+.5*u/d)
        s=time(.068)
        tau=rng.uniform(.0012,.0048)
        add(y,rng.uniform(.01,.43)*np.sin(6.283*f*(s+1.31*s*s))*np.exp(-s/tau)*(1-np.exp(-s/.00065)),u)
    if pour:
        e=np.interp(t,[0,.23,.8,d-.6,d-.15,d],[0,.93,1,.82,.34,0])*(.82+.15*np.sin(t*8.7)+.07*np.cos(t*22))
        y+=.139*band(t,570,2060)+.18*band(t,180,480)+.036*band(t,3100,5000)
    else:
        e=np.sin(t/d*np.pi)**1.28
        y+=.38*band(t,136,410)+.1*band(t,800,1590)
    return y*e
write('water',water(3.64,True))
write('oar',water(1.21,False))
t=time(.25);write('lastdrop',pulse(t,949,.018,.002,-.42)+.53*pulse(t,1711,.013,.003,-.3))
t=time(1.8)
write('drum',pulse(t,114,.127,bend=.82)+pulse(t,172,.08,bend=.52)+pulse(t,324,.085)*.68+band(t,380,1950)*.35*np.exp(-t/.017))
write('ban',pulse(t,715,.046)+pulse(t,968,.03)+pulse(t,388,.076)+.5*band(t,220,2850)*np.exp(-t/.016))
gong=sum(pulse(t,f,d,.0024,.087)*g for f,d,g in [(295,.35,1),(441,.48,.68),(569,.23,.6),(696,.39,.49),(847,.26,.32),(1070,.19,.3),(1284,.29,.18),(1930,.18,.2)])
write('gong',gong+.49*band(t,1210,6540)*np.exp(-t/.105))
p=Path('film.json');doc=json.loads(p.read_text())
for r in doc['shots']:r['events']=[]
def cue(at,name,db,pan=0,speed=1,added=False):
    # Keep cues tied to the source timeline on either side of the new six seconds.
    if at>=59 and not added:at+=6
    start=0
    for r in doc['shots']:
        if start+r['seconds']>at:break
        start+=r['seconds']
    r['events'].append(dict(file=name+'.wav',at=round(at-start,4),db=db,pan=pan,speed=speed))
def voice(y,at,length,knots,scale):
    # Soft attack, glides and tiny fluctuations. No continuous ambience bed.
    t=time(length);u=t/length
    f=np.interp(u,np.linspace(0,1,len(knots)),knots)+22*np.sin(128*t)+13*np.cos(110*t)+band(t,65,144)*2.1
    ph=np.cumsum(f)*np.pi*2/fs
    amp=np.sin(u*np.pi)**.87*(.88+.1*np.cos(t*41)+.04*np.sin(t*167))
    add(y,scale*amp*(np.sin(ph)+.162*np.sin(2*ph+1.28)+.038*np.cos(3*ph)+.014*band(t,1420,4430)),at)
for n in [0,1]:
    x=time(1.12)*0
    if n==0:
        voice(x,0,.144,[1700,1970,2070,1990,1870],.66)
        voice(x,.254,.235,[1840,2260,2520,2413,2010,1860],1)
    else:
        voice(x,0,.089,[1800,2130,2490,2320],.54)
        voice(x,.098,.377,[2290,2090,1920,1650,1740,1570,1670],1)
    y=x.copy()
    for dt,a in [(.044,.113),(.111,.054),(.148,.028),(.183,.017),(.21,.013),(.234,.012)]:
        add(y,x*a,dt)
    write('answer' if n else 'ask',y)
t=time(1.84);y=t*0
for i in range(46):
    u=time(rng.uniform(.044,.14))
    add(y,np.sin(u/u[-1]*np.pi)**1.8*(band(u,590,2300)+band(u,2190,3520)*.34)*rng.uniform(.17,.63),rng.uniform(0,1.69))
write('leaves',y*np.sin(t/1.84*np.pi)**1.48)
t=time(.64);y=t*0
for i in range(5):
    u=time(.115)
    add(y,np.sin(np.pi*u/.115)**2*(band(u,154,681)+.26*band(u,1207,4300)),i*.125)
write('flap',y)
t=time(.41);y=t*0
for i in range(18):
    u=time(.08);q=rng.uniform(.011,.31)
    add(y,(band(u,520,3830)+.44*band(u,2700,5100))*np.exp(-u/rng.uniform(.002,.012))*np.exp(-q*7.8),q)
write('crunch',y+wood[:len(t)]*.36)
t=time(1.77);f=t*0
for i in range(227):
    u=time(.024);add(f,band(u,370,3820)*np.exp(-u/.004)*rng.uniform(.1,1),rng.uniform(.01,1.73))
write('hot',np.sin(np.pi*t/1.77)**.8*(f+.16*band(t,387,3610)))
for i,v in enumerate([.37,6.91,17.04,33.56,44.33,60.43,65.83,68.1]):
    cue(v,'ask',[-15,-16,-18,-14,-16,-15,-15,-18][i],[-.32,-.09,-.48,.41,.31,-.31,-.35,-.37][i],[1,.984,1.02,.978,1.057,.983,1.008,1.03][i])
for i,v in enumerate([1.39,61.96,66.94,69.02]):
    cue(v,'answer',[-15,-15,-14,-18][i],[.31,.57,.33,.31][i],[1,.969,1.019,.982][i])
for v,db,pan,speed in [(4.18,-16,-.21,1.21),(15.57,-14,.12,.86),(16.64,-15,-.39,1.39),(17.16,-10,.35,1.22),(22.38,-18,-.46,1.46),(64.96,-19,.47,1.71)]:cue(v,'leaves',db-5,pan,speed)
for v,db,pan,speed in [(11.72,-16,-.3,1.33),(14.39,-16,.52,1.2),(24.21,-18,-.31,1.38),(43.48,-14,.1,.96),(64.21,-14,.51,1.03),(64.92,-11,.32,1.28)]:cue(v,'flap',db-4,pan,speed)
for k,t in enumerate([18.87,19.42,20.18,21.21,21.76,22.52]):
    cue(t-.04,'crunch',-7-(k%2)*3,-.08+k*.046,1+np.cos(k*17)*.17)
cue(18.83,'wood',-10,.13,2.13)
cue(20.18,'wood',-13,.08,1.86)
for i in range(1,7):cue(23+(10.975+.6*i-10.99)/.798,'step',-11-(i%2)*2,-.33+i*.087,1.19-.08*(i%2))
cue(26.6,'tap',-16,.35,.74);cue(27.85,'china',-16,.22,.73)
cue(28.71,'lastdrop',-19,.05,.84);cue(31.54,'silk',-12,.21,1.67);cue(31.77,'wood',-11,.1,2.1)
cue(32.47,'silk',-19,-.3,1.38)
cue(36.54,'tap',-11,.34,.91);cue(37.43,'wood',-13,-.16,1.45)
cue(37.68,'water',-14,-.09,1.87);cue(38.14,'hot',-15,.12,.87);cue(41.49,'china',-13,.21,1.02)
cue(42.29,'oar',-15,-.31,.85);cue(44.2,'wood',-16,.31,1.42);cue(45.5,'tap',-16,.18,1.1)
cue(46.48,'silk',-18,.27,1.12);cue(47.39,'china',-12,.21,.95);cue(48.3,'silk',-16,.19,.87)
def cue_op(a,name,db,pan,speed):
    cue(51+(a-41)*8/11,name,db,pan,speed)
for a,b,c in [(39.65,-12,.95),(40.29,-10,.91),(40.69,-11,1.2),(41.12,-6,.94),(42.43,-7,1),(43.17,-8,1.15),(43.4,-10,1.08),(44.27,-5,.93),(45.74,-9,1.1),(46,-8,1.2),(46.27,-6,1.235),(47.14,-8,1.14),(47.53,-8,1.3),(48.24,-5,.89),(49.52,-7,1.08),(49.75,-8,1.21),(50,-8,1.3),(50.31,-5,.89)]:cue_op(a,'drum',b,-.19,c)
for a in [40.06,41.65,41.88,42.26,44.75,45.12,46.64,47.77,49.15,49.64,50.13]:cue_op(a,'ban',-9,.31,1.2)
for a,b,c in [(41.1,-9,.93),(44.28,-11,1.3),(48.208,-5,1.25),(50.31,-4,.936)]:cue_op(a,'gong',b,.07,c)
for a in [41.1,43.86,45.75,47.93,50.03]:cue_op(a,'silk',-9,.2,1.08)
# Carry the gong into the reverse shot, then leave air for the first answer.
from scipy.signal import fftconvolve
raw=wavfile.read('audio/gong.wav')[1].astype(float)
for i,d in enumerate((.44,.51)):
    tt=time(1.96)
    hall=band(tt,175,2470)*np.exp(-tt/d)*(1-np.exp(-tt/.028))
    hall[:1600]=0
    tail=fftconvolve(raw,hall)
    name='hall'+str(i)
    write(name,tail)
    cue(57.80+.017*i,name,-22-i*2,-.43 if i==0 else .41,.936)
def insert(at,name,db,pan,speed):
    cue(at,name,db,pan,speed,True)
# The answer has the same two-part falling figure, heard across the open window.
raw=wavfile.read('audio/answer.wav')[1].astype(float)
near=sosfilt(butter(2,2520,btype='lowpass',fs=fs,output='sos'),raw)
far=np.zeros(len(raw)+int(.55*fs))
for dt,s in [(0,1),(.056,.16),(.112,.087),(.149,.056),(.191,.042),(.246,.029),(.319,.021)]:
    add(far,near*s,dt)
write('far-answer',far)
insert(58.84,'silk',-24,-.28,.84)
insert(59.35,'china',-29,-.48,1.18)
insert(59.68,'ask',-15,-.19,.998)
insert(60.56,'far-answer',-20,.58,.981)
insert(61.254,'wood',-21,-.31,1.84)
# Single downstrokes on the actual new wingbeat, no looping wing bed.
for i,length in enumerate([.158,.129,.111]):
    w=time(length)
    u=w/length
    env=np.sin(u*np.pi)**2.85
    raw=.58*band(w,167,545)+.23*band(w,455,903)+.095*band(w,1580,3770)
    write('wing'+str(i),env*raw+.053*band(w,991,3127)*np.sin(u*np.pi)**1.8)
# Two turns of the same call-and-answer, then a conspicuous empty third response.
insert(2.41,'ask',-16,-.31,1.026)
insert(3.41,'answer',-15,.34,.988)
insert(4.59,'wood',-26,.31,2.17)
insert(5.101,'wood',-23,.35,1.83)
insert(5.165,'wing0',-18,.32,1.07)
insert(5.479,'wing1',-21,.51,1.012)
insert(5.79,'wing2',-26,.7,1.16)
insert(6.129,'wing0',-21,-.17,.97)
insert(6.57,'wood',-21,-.06,1.74)
insert(8.92,'wood',-24,-.09,1.54)
insert(8.985,'wing0',-17,-.08,.978)
insert(9.266,'wing1',-18,.15,1.086)
insert(9.559,'wing2',-21,.33,1.13)
insert(9.845,'wing1',-24,.51,1.06)
insert(61.318,'wing0',-18,-.24,1)
insert(61.608,'wing1',-22,-.09,1.02)
insert(61.905,'wing2',-24,.04,1.13)
insert(62.188,'wing0',-27,.17,1.19)
insert(63.48,'oar',-23,.34,.91)
insert(64.342,'wing0',-24,-.13,1.06)
insert(64.642,'wing1',-21,-.31,.89)
insert(64.973,'wood',-18,-.31,1.41)
insert(65.17,'wing2',-26,-.32,.76)
insert(65.719,'oar',-28,-.43,1.19)
cue(43.19,'china',-23,-.36,.83)
cue(49.81,'silk',-23,.25,.89)
cue(44.42,'flap',-27,.36,1.56)
cue(65.49,'flap',-26,.37,1.43)
cue(65.29,'wood',-14,.33,1.75)
cue(69.96,'oar',-19,-.36,.76);cue(73.17,'oar',-19,.04,.82)
p.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
