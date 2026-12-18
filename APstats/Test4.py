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
    choice = int(input(("1.)Calc Function Rules\n2.)Binomal ID\n3.)Normal Distro\n4.)Binomal Prob Form\n5.)Equastions")))
    if choice == 1:
        print("NormCdf(Lower, upper, mean, std)\n What poprtion of people fall below or above 'x'")
        input()
        FillSpace("SMALL")
        print("Invnorm(perc, mean, sdt)\n What value marks this percentile")
        input()
        print("Invnorm(prob, 0, 1)\n gives z-score")
        FillSpace("SMALL")
        print("BinomPdf(Trials, Prob, #sucess)\n The % times somthing will be sucessful")
        input()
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
        input()
    elif choice == 3:
        print("Empyrical - Norm Test")
        print("mean +- std => 68%")
        input()
        print("mean +- 2std => 95%")
        input()
        print("mean +- 3std => 99.7")
        input()
        print("0.3 | 2.1 | 13.6 | 34.1")
        input()
    elif choice ==4:
        print("P(X=3)=(T/X)p^x(1-p)^n-x")
        input()
        print("X=Sucesses\nT=Trials\np=percentage")
        input()
        print("(t/x) = T!/x!(T-x)!\nmath=>prob=>nCr\ntCx")
        input()
    elif choice == 5:
        print("Random Variables")
        input()
        print("mean\nsum(x*prob(x))")
        input()
        print("Standard Dev\nsqrt(sum(x-mean)**2 * Prob(x))")
        input()
        print("Binomal")
        print("mean\nN*prob")
        input()
        print("STD\nsqrt(n*prob*(1-p))")
        input()
        print("(x1-x2)/(z1-z2)")
        input()
        print("mean\nx-z*std")
        input()
        print("Expected Value\n np")
        input()