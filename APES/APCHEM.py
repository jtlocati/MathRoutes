# APES chemistry. Enter=next, q=quit
D="""O3 1: NO2+sun -> NO+O
O3 2: O+O2 -> O3
Smog: NOx+VOC+sun -> O3
NOx: N2+O2+heat -> 2NO
2NO+O2 -> 2NO2
SO2+H2O+O2 -> H2SO4
SO3+H2O -> H2SO4
NO2+H2O+O2 -> HNO3
Scrub: CaCO3+SO2->CaSO3+CO2
CatConv: 2CO+O2 -> 2CO2
CatConv: 2NO -> N2+O2
CatConv: HC+O2 -> CO2+H2O
CH4+2O2 -> CO2+2H2O
Complete: fuel+O2->CO2+H2O
Incomplete: low O2 -> CO
Coal: C+O2 -> CO2
U235+n->atoms+2-3n+energy
CFC 1: Cl+O3 -> ClO+O2
CFC 2: ClO+O -> Cl+O2
Landfill: no O2 -> CH4+CO2
Acid lake fix: add CaCO3
pH<7 acid, 7 neutral
Each pH step = 10x
Acid rain: pH below 5.6"""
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
