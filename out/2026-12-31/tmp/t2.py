import sys,re;sys.path.insert(0,'scripts')
import deck_reel as d, numpy as np, reel_voice
from deck_reel import Word
rt=reel_voice.RATE;tt=np.arange(int(4*rt))/rt
b=lambda a,e:((tt>=a)&(tt<e))*.3*np.sin(2*np.pi*180*tt)
v=b(.5,1.4)+b(2,2.6)+b(2.62,3.4)
w=[Word("Late",.62,1.)];d.snap_to_voice(w,v,rt);print(w[0].t0, .62-1/d.FPS)
