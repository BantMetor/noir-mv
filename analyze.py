import numpy as np,subprocess
x=np.frombuffer(subprocess.check_output('ffmpeg -loglevel error -i base.ogg -map 0:a -ac 1 -ar 22050 -f f32le -'),'<f4')
N=1024
s=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,N)[::110]*np.hanning(N)))
e=np.array([np.linalg.norm(s[:,a:b],axis=1) for a,b in [(1,6),(6,60),(100,480)]])
e/=np.percentile(e,98,axis=1)[:,None]
t=(np.arange(len(s))*110+512)/22050
np.save('music',[t,*e])
for v in e:
 print('peak',np.angle(np.sum(np.maximum(0,np.diff(v))*np.exp(2j*np.pi*t[1:]*143/60)))/6.283)
for i in range(0,146,4):
 print(i,*[''.join(' .-+oO#@'[min(7,int(8*j))] for j in v[(t>=i)&(t<i+4)].reshape(-1)[:780].reshape(-1,39).mean(1)) for v in e] if i<144 else [])
