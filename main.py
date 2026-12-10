from bisect import*
*d,=map(int,open(0).read().split())
i=1
while d[i:]:
 t=[]
 for x in d[i+1:i+1+d[i]]:t[(j:=bisect_left(t,x)):j+1]=x,
 print(len(t));i+=d[i]+1