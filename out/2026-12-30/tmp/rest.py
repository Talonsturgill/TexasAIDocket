import yaml,subprocess,sys,time
d=yaml.safe_load(open('.github/workflows/guards.yml'));st=d['jobs']['gates']['steps']
i=[k for k,s in enumerate(st) if 'email_check.py --all' in s.get('run','')][0]
for s in st[i+1:]:
    if 'run' not in s or 'pip install' in s['run'] or 'npm' in s['run']: continue
    t=time.time()
    r=subprocess.run(['bash','-e','-c',s['run']],capture_output=True,text=True,env={**__import__('os').environ,'PAID_OUTPUTS_OFFLINE':'1'})
    print('ok ' if r.returncode==0 else 'RED',round(time.time()-t),s.get('name'),flush=True)
    if r.returncode: print((r.stdout+r.stderr)[-900:],flush=True)
print('END',flush=True)
