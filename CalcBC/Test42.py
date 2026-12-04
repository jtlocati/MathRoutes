def clear():
    for i in range(10):
        print("")

cont = True

while cont:
    print("1.) Trig Derivatives")
    print("2.) Optimization Equations")
    print("3.) Related Rates Equations")
    print("4.) Exit")

    choce = int(input("Choose:"))
    clear()

    if choce == 1:
        print("TRIG DERIVATIVES")

        print("sin(x) = cos(x)")
        input("")

        print("cos(x) = -sin(x)")
        input("")

        print("tan(x) = sec(x)^2")
        input("")

        print("cot(x) = -csc(x)^2")
        input("")

        print("sec(x) = sec(x)*tan(x)")
        input("")

        print("csc(x) = -csc(x)*cot(x)")
        input("")

        clear()

    elif choce == 2:
        print("OPTIMIZATION EQUATIONS")

        print("RECTANGLE")
        print("Area = x*y")
        print("Perimeter = 2*x+2*y")
        input("")

        print("STANDARD FENCING")
        print("F = 2*x+2*y")
        print("A = x*y")
        input("")

        print("FENCING ALONG RIVER")
        print("F = 2*x+y")
        print("A = x*y")
        input("")

        print("FENCING WITH 1 DIVIDER")
        print("F = 3*x+2*y")
        print("A = x*y")
        input("")

        print("FENCING WITH 2 DIVIDERS")
        print("F = 4*x+2*y")
        print("A = x*y")
        input("")

        print("MINIMUM FENCING COST")
        print("C = price*(2*x+2*y)")
        print("A = x*y")
        input("")

        print("RECTANGULAR BOX")
        print("V = l*w*h")
        print("SA = 2*l*w+2*l*h+2*w*h")
        input("")

        print("OPEN TOP BOX")
        print("V = x*(L-2*x)*(W-2*x)")
        input("")

        print("CYLINDER")
        print("V = pi*r^2*h")
        print("SA = 2*pi*r^2+2*pi*r*h")
        input("")

        clear()

    elif choce == 3:
        print("RELATED RATES EQUATIONS")

        print("CIRCLE")
        print("A = pi*r^2")
        print("C = 2*pi*r")
        input("")

        print("SPHERE")
        print("V = (4/3)*pi*r^3")
        print("SA = 4*pi*r^2")
        input("")

        print("CYLINDER")
        print("V = pi*r^2*h")
        print("SA = 2*pi*r^2+2*pi*r*h")
        input("")

        print("CONE")
        print("V = (1/3)*pi*r^2*h")
        print("Similar triangles:")
        print("r/h = R/H")
        input("")

        print("RECTANGLE")
        print("A = x*y")
        print("P = 2*x+2*y")
        input("")

        print("RECTANGULAR BOX")
        print("V = l*w*h")
        input("")

        print("CUBE")
        print("V = x^3")
        print("SA = 6*x^2")
        input("")

        print("TRIANGLE")
        print("A = (1/2)*b*h")
        input("")

        print("LADDER / DISTANCE")
        print("x^2+y^2 = z^2")
        input("")

        print("SHADOW PROBLEMS")
        print("Use similar triangles")
        print("h1/b1 = h2/b2")
        input("")

        clear()

    else:
        cont = False