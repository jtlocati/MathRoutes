def clear():
    for i in range(10):
        print("")
cont = True
while cont:
    print("1.) Derv Test Theo\n2.) MVT\n3.) Linearization\n4.)Optimization\nRelated Rates")
    choce = int(input("Choose:"))
    if choce == 1:
        print("1.)Find f'(x)")
        input("")
        print("2.)Set f'(x) = 0 and solve (CRITICAL NUMBERS)")
        input("")
        print("3.)Make sign chart using f'(x) (INCRECE/DECREACE)")
        input("")
        print("4.)Id '-'&'+' (MIN/MAX)")
        input("")
        print("5.)Find f''(x)")
        input("")
        print("6.)Set f''(x)=0 (INFLECTION POINTS)")
        input("")
        print("7.)Make f''(x) Sign Chart (f''(x) => f''(x)) (DETERMINE CONCAVITY)")
        input("")
        print("8.)ID Where f''(x) changes signs (FIND INFLECTION POINTS)")
        input("")
        clear()
    elif choce == 2:
        print("MEAN VALUE THEOREM (MVT)")

        print("1.) Identify interval [a,b]")
        input("")

        print("2.) Confirm f(x) is continuous on [a,b]")
        input("")

        print("3.) Confirm f(x) is differentiable on (a,b)")
        print("    If not, MVT does not apply")
        input("")

        print("4.) Find f(a) and f(b)")
        input("")

        print("5.) Calculate average rate of change")
        print("    m = (f(b)-f(a))/(b-a)")
        input("")

        print("6.) Find f'(x)")
        input("")

        print("7.) Set f'(x) = m")
        input("")

        print("8.) Solve for x (c value)")
        input("")

        print("9.) Confirm a < c < b")
        print("    Discard solutions outside (a,b)")
        input("")
        clear() 
    elif choce == 3:
        print("LINEARIZATION")

        print("1.) Identify f(x) and a")
        print("    If a is not given, choose a nearby")
        print("    value that is easy to evaluate")
        input("")

        print("2.) Find f(a)")
        input("")

        print("3.) Find f'(x)")
        input("")

        print("4.) Find f'(a)")
        input("")

        print("5.) Construct linearization equation")
        print("    L(x) = f(a) + f'(a)(x-a)")
        input("")

        print("6.) Plug requested x-value into L(x)")
        print("    (APPROXIMATION)")
        input("")

        print("7.) If asked, compare to actual f(x)")
        print("    Error = abs(f(x)-L(x))")
        input("")

        print("8.) If asked, find f''(x)")
        print("    Check concavity between a and x")
        print("    Concave UP = Underestimate")
        print("    Concave DOWN = Overestimate")
        input("")
        clear()
