quit = False

while quit == False:

    print("\n--- CALCULUS NOTES ---")
    print("1.) TRIG DERIVATIVES")
    print("2.) INVERSE TRIG")
    print("3.) SQRT DERIVATIVES")
    print("4.) LN DERIVATIVES")
    print("5.) LOG DERIVATIVES")
    print("6.) EXPONENTIAL DERIVATIVES")
    print("7.) GRAPHING f'(x)")
    print("8.) CHAIN RULE - TRIG")
    print("9.) QUIT")

    option = input("CHOOSE WHAT YA NEED: ")

    if option == "1":
        print("\nTRIG DERIVATIVES")
        print("sin(x) -> cos(x)")
        input()
        print("cos(x) -> -sin(x)")
        input()
        print("tan(x) -> sec(x)^2")
        input()
        print("csc(x) -> -csc(x)cot(x)")
        input()
        print("sec(x) -> sec(x)tan(x)")
        input()
        print("cot(x) -> -csc(x)^2")
        input()

    elif option == "2":
        print("\nINVERSE TRIG")
        print("arcsin(x) -> 1/sqrt(1-x^2)")
        input()
        print("arccos(x) -> -1/sqrt(1-x^2)")
        input()
        print("arctan(x) -> 1/(1+x^2)")
        input()
        print("arccot(x) -> -1/(1+x^2)")
        input()
        print("arcsec(x) ->")
        print("1/(abs(x)*sqrt(x^2-1))")
        input()
        print("arccsc(x) ->")
        print("-1/(abs(x)*sqrt(x^2-1))")
        input()

    elif option == "3":
        print("\nSQRT DERIVATIVES")
        print("sqrt(x) -> 1/(2sqrt(x))")
        input()
        print("sqrt(u) -> u'/(2sqrt(u))")
        input()
        print("x^(1/2) -> (1/2)x^(-1/2)")
        input()
        print("EXAMPLE:")
        print("sqrt(3x) -> 3/(2sqrt(3x))")
        input()

    elif option == "4":
        print("\nLN DERIVATIVES")
        print("ln(x) -> 1/x")
        input()
        print("ln(u) -> u'/u")
        input()
        print("ln(abs(u)) -> u'/u")
        input()
        print("ln(sqrt(x)) -> 1/(2x)")
        input()
        print("ln(x^n) -> n/x")
        input()
        print("EXAMPLE:")
        print("ln(1+e^x) -> e^x/(1+e^x)")
        input()

    elif option == "5":
        print("\nLOG DERIVATIVES")
        print("log10(x) -> 1/(x*ln(10))")
        input()
        print("log10(u) -> u'/(u*ln(10))")
        input()
        print("log_a(x) -> 1/(x*ln(a))")
        input()
        print("log_a(u) -> u'/(u*ln(a))")
        input()
        print("Remember: a>0 and a!=1")
        input()

    elif option == "6":
        print("\nEXPONENTIAL DERIVATIVES")
        print("e^x -> e^x")
        input()
        print("e^u -> e^u*u'")
        input()
        print("a^x -> a^x*ln(a)")
        input()
        print("a^u -> a^u*ln(a)*u'")
        input()
        print("EXAMPLE:")
        print("2^(x^2) ->")
        print("2x*2^(x^2)*ln(2)")
        input()


    else:
        quit = True
        print("GOOD LUCK!")