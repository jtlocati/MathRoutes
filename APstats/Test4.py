def FillSpace(type="BIG"):
    if type.upper() == "SMALL":
        for i in range(5):
            print("")
        return
    for i in range(10):
        print("")
    return
    
cont = True
while cont:
    choice = int(input(("1.)Calc Function Rules\n2.)Binomal ID\n3.)Normal Distro\n")))
    if choice == 1:
        print("NormCdf(Lower, upper, mean, std)\n What poprtion of people fall below or above 'x'")
        input()
        FillSpace("SMALL")
        print("Invnorm(perc, mean, sdt)\n What value marks this percentile")
        input()
        FillSpace("SMALL")
        print("BinomPdf(Trials, Prob, #sucess)\n The % times somthing will be sucessful")
        input
        FillSpace("SMALL")
        print("BinomCdf(Trials, Prob, Cutoff num)\n finds the % times sucessful somthing will be up to that cutoff number")
        input()
        FillSpace()
    elif choice == 2:
        print("B - Binary")
        input()
        print("I - Independent")
        input()
        print("N - Fixed Number of Trials")
        input()
        print("S - Same Probability")
        