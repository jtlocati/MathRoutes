# APES ordered lists. Enter=next, q=quit
D="""Atmos up: tropo, strato,
 meso, thermo, exo
Ozone layer: stratosphere
Humans/weather: troposphere
Coal low-high: peat,
 lignite, subbituminous,
 bituminous, anthracite
Irrigation best-worst:
 drip, spray, flood, furrow
3Rs most-least energy:
 recycle, reuse, reduce
Power: burn, boil, steam,
 turbine, generator, grid
Criteria: SO2 NOx CO
 PM O3 lead
Haz waste: ignitable,
 reactive, corrosive, toxic"""
i=0
n=len(D)
while i<n:
 j=D.find("\n",i)
 if j<0:
  j=n
 print(D[i:j])
 if input()=="q":
  break
 i=j+1
