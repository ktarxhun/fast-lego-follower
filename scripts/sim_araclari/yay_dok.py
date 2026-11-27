import sys, os, math
S='/tmp/claude-1000/-home-kuzey/1ff4d915-9592-40b5-886f-770a8ca57401/scratchpad'
sys.path.insert(0, 'scripts'); sys.path.insert(0, S)
import numpy as np, pybricks_sim_kalibre as ps, pyb2_sim_tara as pt
kd, yon, t0, t1 = float(sys.argv[1]), sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
adim = int(sys.argv[5]) if len(sys.argv) > 5 else 20
K=[]; eski=ps.PybricksSimWorld.step
def step(self, dt):
    r=eski(self,dt)
    if t0 <= self.t_ms <= t1:
        n=[self.read_reflection(p) for p in 'CEFD']
        n=[max(0,min(100,(v-12.5)*100/87.5)) for v in n]
        K.append((self.t_ms,self.x,self.y,math.degrees(self.h-self.h0),self.cmd_dc[0],self.cmd_dc[1],self.v[0],self.v[1],*n))
    return r
ps.PybricksSimWorld.step=step
t,d,o,txt=pt.kos(kd,yon,log=True)
son=-1e9
for r in K:
    if r[0]-son>=adim:
        son=r[0]; print('t%5d x%5.0f y%5.0f yaw%6.1f cmd%5.0f%5.0f v%5.0f%5.0f  s %3.0f %3.0f %3.0f %3.0f'%r)
for l in txt.splitlines():
    p=l.split()
    if p[0]=='KZK' and t0<=float(p[1])<=t1 and p[2]!='T': print(l)
