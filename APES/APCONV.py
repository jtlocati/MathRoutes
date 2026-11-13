# APES conversions. Enter=next, q=quit
D="""1 kW = 1,000 W
1 MW = 1,000 kW
1 GW = 1,000 MW
1 W = 1 joule/second
kWh = 1000 W for 1 hr (ENERGY)
1 kWh = 3.6 MJ = 3,412 BTU
kilo=10^3 mega=10^6
giga=10^9 tera=10^12
hecto=10^2 milli=10^-3
micro=10^-6
1 kg = 2.2 lbs
1 metric ton = 1,000 kg
1 gallon = 3.79 L
kWh = W x hours / 1000
Cost = kWh x price/kWh
% change=(new-old)/old x100
% of total = part/whole x100
Per capita = total/population
Efficiency=out/in x100
EROEI = energy out/energy in
Dim analysis: cancel units
Sci x: mult nums, ADD exp
Sci /: div nums, SUBTRACT exp"""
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
