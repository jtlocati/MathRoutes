# APES calculators. Shows work.
def num(p):
 while True:
  try:
   return float(input(p))
  except ValueError:
   print("number please")

while True:
 print("1)%change 2)cost")
 print("3)W/kW/MW 4)per cap")
 print("5)effic 6)quit")
 s=num(">")
 if s==1:
  o=num("old:")
  w=num("new:")
  r=(w-o)/o*100
  print("("+str(w)+"-"+str(o)+")/"+str(o)+"x100")
  print("="+str(round(r,2))+"%")
 elif s==2:
  w=num("watts:")
  h=num("hrs/day:")
  d=num("days:")
  p=num("$/kWh:")
  t=h*d
  k=w*t/1000
  print("hrs="+str(t))
  print("kWh="+str(w)+"x"+str(t)+"/1000")
  print("   ="+str(round(k,3)))
  print("$="+str(round(k*p,2)))
 elif s==3:
  print("1)W>kW 2)kW>W")
  print("3)kW>MW 4)MW>kW")
  c=num(">")
  v=num("value:")
  if c==1 or c==3:
   print("="+str(v/1000))
  else:
   print("="+str(v*1000))
 elif s==4:
  t=num("total:")
  p=num("people:")
  print("="+str(t/p)+" per person")
 elif s==5:
  u=num("useful out:")
  e=num("energy in:")
  print("="+str(round(u/e*100,2))+"%")
 elif s==6:
  break
 input("")
