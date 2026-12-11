from glob import*;from bisect import*
for f in glob('/input/*'):
 d=map(int,open(f).read().split());o=''
 for _ in[0]*next(d):
  b=[]
  for x in[next(d)for _ in[0]*next(d)]:
   i=bisect_left(b,x);b[i:i+1]=[x]
  o+=f'{len(b)}\n'
 open('/output/'+f[7:-2]+'out','w').write(o)
