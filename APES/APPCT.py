# APES percentages. Enter=next, q=quit
D="""Salt water: 97%
Freshwater: 3%
Fresh in ice: 70% of fresh
Accessible: <1%
Water ag: 70%
Water industry: 20%
Water homes: 10%
Top home use: toilets
Drip irr: >95%
Spray irr: 75-95%
Flood irr: 80%
Furrow irr: 65%
Air N2: 78%
Air O2: 21%
Air Ar: 0.93%
Air CO2: 0.04%
World fossil fuel: 80%
US oil: 37% (most)
US nat gas: 29%
US coal: 15%
US renewables: 10%
US nuclear: 9% (least)
Coal plant eff: 35%
Combined cycle: 60%
Cogeneration: up to 90%
Gas = half CO2 of coal
Trophic: 10% passed on
MSW paper: 26% (most)
MSW food: 15%
MSW yard: 13%
MSW plastic: 13%
MSW metal: 9%
MSW rubber/textile: 9%
MSW wood: 6%
MSW glass: 4% (least)
MSW to landfill: 53%
Incinerate: -90% volume
Recycle Al: saves 95%
US trash: 4.4 lb/person/day"""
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
