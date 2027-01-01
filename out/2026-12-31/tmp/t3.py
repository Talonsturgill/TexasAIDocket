import sys;sys.path.insert(0,'scripts')
import deck_reel as d, numpy as np, reel_voice, video_gate as g, re
t=reel_voice.trim(reel_voice.resample(*reel_voice.stub_synth("Texas opened a new office for data centers.")),reel_voice.RATE)
r=reel_voice.RATE; v=np.concatenate([np.zeros(int(.2*r)),t,np.zeros(r)])
a=d.speech_runs(v,r)[0][0]; l,th=g.voice_level(v,r); print("runs",a,"gate",g.onset_after(l,th,0,3),th)
for txt in ("Texas opened a new office.","The agency says the system went live in October."):
  for lead in (.2,.3):
    t=reel_voice.trim(reel_voice.resample(*reel_voice.stub_synth(txt)),r); v=np.concatenate([np.zeros(int(lead*r)),t,np.zeros(r)])
    w=d.time_words(txt,t,r,lead); m=w[0].t0; d.snap_to_voice(w,v,r); l,th=g.voice_level(v,r)
    print(lead,"modelled",round(m,3),"snapped",round(w[0].t0,3),"runs",round(d.speech_runs(v,r)[0][0],3),"gate",g.onset_after(l,th,0,3))
