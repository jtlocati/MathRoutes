CONT = True
while CONT == True:
    Choice = int(input("1.)Quiz Solutions\n2.)General Steps\n3.)Quit"))

    if (Choice == 1):
        print("1)Local Max @ x=-1, Local Min @ x=1/2")
        input("")
        print("2a)Crit Nums => x= 1,2,4")
        input("")
        print("2a)Local MAX @ x=2, Local MIN @ x=4")
        input("")
        print("2b) Inflection Points @ x=1, 1.634, 3.366")
        input("")
        print("2c)\nIncreceing: (-infinity, 2) U (4, infinity)\nDecreceing: (2, 4)")
        input("")
        print("2d)\nConcave up: (1, 1.634)\nConcave Down: (-infinity, 1) U (1.634, 3.366)")
        input("")
        for i in range(10):
            print(" ")


    elif (Choice == 2):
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
        for i in range(10):
            print(" ")

    elif (Choice == 3):
        CONT = False