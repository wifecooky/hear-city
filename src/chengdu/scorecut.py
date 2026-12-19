import subprocess as sp, numpy as np
from scipy.io import wavfile
from media import pcm
from mix import balance
fs=48000
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','Chengdu-A.m4a','-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2)
m=np.zeros((fs*84,2))
def section(start,src,dur,env):
    i,j,n=[round(v*fs) for v in [start,src,dur]]
    if len(x) < j + n:
        raise ValueError('成都 A 版配乐需要至少 171.60 秒，请核对原曲')
    y=x[j:j+n]
    t=np.arange(len(y))/fs+start
    ts,db=zip(*env)
    amp=10**(np.interp(t,ts,db)/20)
    amp*=np.minimum(1,np.minimum(t-start,start+dur-t)/.015).clip(0)
    m[i:i+len(y)] += y*amp[:,None]
# Follow the two birds, leave the response in the open, bring the strings back.
section(2.38,0,56.62,[(2.38,-26),(2.85,-8.5),(3.94,-7),(4.66,1.1),(5.53,1),(6.47,-4),(6.91,-10),(7.39,-16),(7.82,-25),(8.26,-23),(8.65,-7.5),(9.44,1.7),(14.7,2),(16.12,-5),(17.1,-8),(18.35,-5),(19.8,-4),(21.6,-5),(23.17,-2),(28,-2),(31.7,-1),(33.25,-8),(34.27,-10),(35.8,-5),(37,0),(41.5,-3),(42.2,-1),(44.3,-6),(45.1,-5),(47,-2),(49,-3),(51.2,-5),(54.5,-4),(55.93,-7),(57.69,-9),(58.11,-12),(58.54,-26),(59,-72)])
# As the bird leaves the balustrade, follow it with a short plucked answer
# from the same Suno take. The ending resumes on its original beat.
section(60.96,148.69,5.97,[(60.96,-49),(61.16,-13),(61.55,-5.8),(62.77,-1.5),(64.36,-1),(64.93,-2.7),(65.29,-9.3),(65.69,-30),(66.20,-72)])
section(68.41,156.01,15.59,[(68.41,-52),(68.79,-12),(69.29,-.5),(71,0),(71.72,-4.5),(73.47,-4),(74,-3),(75.62,-4.5),(76.23,1),(79.3,0),(82,.15),(84,-18)])
wavfile.write('build/music.wav',fs,(.87*np.tanh(m/.87)).astype('<f4'))

fx = pcm('build/effects.wav', 84, wide=True)
score = pcm('build/music.wav', 84, wide=True)
mixed, stats = balance(fx, score, -16.0)
wavfile.write('build/mix.wav', fs, mixed)
print(stats)
