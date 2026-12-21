vs=[];cs=[];fs=[]
for loop in range(97):
 t=tau*loop/96
 strip((0,0,-.001),(.43*cos(t),.28*sin(t),-.001),(.008,.005,.032),(.065,.064,.171))
mesh('Pool of light',vs,fs,cs)

