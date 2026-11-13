# APES Project 1 review
# Menu style based on Mod9_notes.py.
# Calculator-safe: no f-strings, no re, no extra imports,
# so it should also run on a TI-84 Python edition.


# ----------------------------
# DATA
# Each section is a list of (item, value) pairs.
# Edit facts here without touching the menu code.
# ----------------------------

CONVERSIONS = [
    ("1 kW", "1,000 W"),
    ("1 MW", "1,000 kW = 10^6 W"),
    ("1 GW", "1,000 MW = 10^9 W"),
    ("1 W", "1 joule per second"),
    ("kWh", "1,000 W for 1 hour (ENERGY, not power)"),
    ("1 kWh", "3.6 MJ = about 3,412 BTU"),
    ("kilo k", "10^3"),
    ("mega M", "10^6"),
    ("giga G", "10^9"),
    ("tera T", "10^12"),
    ("hecto h", "10^2"),
    ("milli m", "10^-3"),
    ("micro u", "10^-6"),
    ("1 kg", "about 2.2 lbs"),
    ("1 metric ton", "1,000 kg"),
    ("1 gallon", "about 3.79 L"),
    ("W to kWh", "W x hours / 1000"),
    ("Cost", "kWh x price per kWh"),
    ("Percent change", "(new - old) / old x 100"),
    ("Percent of total", "part / whole x 100"),
    ("Per capita", "total / population"),
    ("Efficiency", "useful out / energy in x 100"),
    ("EROEI", "energy out / energy invested"),
    ("Dim. analysis", "multiply by factors so units cancel"),
    ("Sci note: x", "multiply nums, ADD exponents"),
    ("Sci note: /", "divide nums, SUBTRACT exponents"),
]

PERCENTAGES = [
    ("Salt water", "about 97% of Earth's water"),
    ("Freshwater", "about 3%"),
    ("Freshwater in ice", "about 70% of freshwater"),
    ("Accessible water", "less than 1%"),
    ("Water: agriculture", "about 70%"),
    ("Water: industry", "about 20%"),
    ("Water: households", "about 10%"),
    ("Top home water use", "toilet flushing"),
    ("Drip irrigation", "over 95% efficient"),
    ("Spray irrigation", "75-95%"),
    ("Flood irrigation", "about 80%"),
    ("Furrow irrigation", "about 65%"),
    ("Air: N2", "78%"),
    ("Air: O2", "21%"),
    ("Air: Ar", "0.93%"),
    ("Air: CO2", "about 0.04%"),
    ("World fossil fuels", "about 80% of energy"),
    ("US petroleum", "about 37% (largest)"),
    ("US natural gas", "about 29%"),
    ("US coal", "about 15%"),
    ("US renewables", "about 10%"),
    ("US nuclear", "about 9% (smallest)"),
    ("Coal plant eff.", "about 35%"),
    ("Combined cycle eff.", "about 60%"),
    ("Cogeneration eff.", "up to 90%"),
    ("Gas vs coal CO2", "gas is about half"),
    ("Trophic transfer", "about 10% passed on"),
    ("MSW paper", "about 26% (largest)"),
    ("MSW food", "about 15%"),
    ("MSW yard", "about 13%"),
    ("MSW plastics", "about 13%"),
    ("MSW metals", "about 9%"),
    ("MSW rubber/textile", "about 9%"),
    ("MSW wood", "about 6%"),
    ("MSW glass", "about 4% (smallest)"),
    ("MSW to landfills", "about 53%"),
    ("Incineration", "cuts volume about 90%"),
    ("Recycled aluminum", "saves about 95% energy"),
    ("US trash/person/day", "about 4.4 lbs (2 kg)"),
]

CHEMISTRY = [
    ("Ozone step 1", "NO2 + sunlight -> NO + O"),
    ("Ozone step 2", "O + O2 -> O3"),
    ("Smog recipe", "NOx + VOCs + sunlight -> O3"),
    ("NOx forms", "N2 + O2 + high heat -> 2NO"),
    ("NO to NO2", "2NO + O2 -> 2NO2"),
    ("Sulfuric acid", "SO2 + H2O + O2 -> H2SO4"),
    ("Sulfuric (alt)", "SO3 + H2O -> H2SO4"),
    ("Nitric acid", "NO2 + H2O + O2 -> HNO3"),
    ("Scrubber", "CaCO3 + SO2 -> CaSO3 + CO2"),
    ("Cat. conv. CO", "2CO + O2 -> 2CO2"),
    ("Cat. conv. NO", "2NO -> N2 + O2"),
    ("Cat. conv. HC", "hydrocarbons + O2 -> CO2 + H2O"),
    ("Methane burning", "CH4 + 2O2 -> CO2 + 2H2O"),
    ("Complete combustion", "fuel + O2 -> CO2 + H2O"),
    ("Incomplete comb.", "low O2 -> CO + soot"),
    ("Coal burning", "C + O2 -> CO2"),
    ("Fission", "U-235 + n -> smaller atoms + 2-3 n + energy"),
    ("CFC step 1", "Cl + O3 -> ClO + O2"),
    ("CFC step 2", "ClO + O -> Cl + O2 (Cl repeats)"),
    ("Landfill gas", "organic waste, no O2 -> CH4 + CO2"),
    ("Fix acid lakes", "add limestone CaCO3"),
    ("pH", "<7 acid, 7 neutral, >7 base, 10x per step"),
    ("Acid rain pH", "below 5.6 (normal rain is 5.6)"),
]

ORDERED = [
    ("Atmosphere (up)", "tropo, strato, meso, thermo, exo"),
    ("Ozone layer", "stratosphere"),
    ("Humans + weather", "troposphere"),
    ("Coal, low to high", "peat, lignite, subbit., bitum., anthracite"),
    ("Irrigation best-worst", "drip, spray, flood, furrow"),
    ("3 Rs most-least energy", "recycle, reuse, reduce"),
    ("Electricity steps", "burn, boil, steam, turbine, generator, grid"),
    ("6 criteria pollutants", "SO2, NOx, CO, PM, O3, lead"),
    ("Hazardous waste traits", "ignitable, reactive, corrosive, toxic"),
]


# ----------------------------
# DISPLAY HELPERS
# ----------------------------

def show_section(title, rows):
    # Walk one line at a time. The empty input() is the pause,
    # same as the input("") calls in Mod9_notes.py.
    print("=== " + title + " ===")
    count = 1
    total = len(rows)
    for row in rows:
        item = row[0]
        value = row[1]
        print(str(count) + "/" + str(total) + " " + item + ":")
        print("  " + value)
        answer = input("")
        # Typing q at a pause jumps back to the menu early.
        if answer.strip().lower() == "q":
            return
        count = count + 1


def longest_item(sections):
    # Find the longest item name so the table columns line up.
    # str.ljust is avoided on purpose since some calculator
    # Python builds do not have it.
    longest = 0
    for section in sections:
        rows = section[1]
        for row in rows:
            if len(row[0]) > longest:
                longest = len(row[0])
    return longest


def show_table(sections):
    # One general table with everything, no pauses between rows.
    width = longest_item(sections)
    for section in sections:
        title = section[0]
        rows = section[1]
        print("")
        print("=== " + title + " ===")
        for row in rows:
            item = row[0]
            value = row[1]
            padding = " " * (width - len(item))
            print(item + padding + " | " + value)
    input("Enter to return to menu")


def ask_number(prompt):
    # Keep asking until we get a number, so a typo
    # does not crash the whole program.
    while True:
        raw = input(prompt)
        try:
            return float(raw)
        except ValueError:
            print("Enter a number")


# ----------------------------
# CALCULATORS
# ----------------------------

def percent_change():
    old = ask_number("Old value: ")
    new = ask_number("New value: ")
    if old == 0:
        print("Old value can't be 0")
        return
    difference = new - old
    result = difference / old * 100
    print("(" + str(new) + " - " + str(old) + ") / " + str(old) + " x 100")
    print("= " + str(round(result, 3)) + "%")
    if result < 0:
        print("(a decrease)")
    else:
        print("(an increase)")


def energy_cost():
    watts = ask_number("Watts: ")
    hours = ask_number("Hours per day: ")
    days = ask_number("Days: ")
    price = ask_number("Price per kWh ($): ")

    # Show each step, since FRQs want the work shown.
    total_hours = hours * days
    kwh = watts * total_hours / 1000
    cost = kwh * price
    print("Hours = " + str(hours) + " x " + str(days) + " = " + str(total_hours))
    print("kWh = " + str(watts) + " x " + str(total_hours) + " / 1000")
    print("    = " + str(round(kwh, 3)) + " kWh")
    print("Cost = " + str(round(kwh, 3)) + " x " + str(price))
    print("     = $" + str(round(cost, 2)))


def power_convert():
    print("1)W to kW\n2)kW to W\n3)kW to MW\n4)MW to kW")
    choice = ask_number(">Select: ")
    value = ask_number("Value: ")
    if choice == 1:
        print(str(value) + " W = " + str(value / 1000) + " kW")
    elif choice == 2:
        print(str(value) + " kW = " + str(value * 1000) + " W")
    elif choice == 3:
        print(str(value) + " kW = " + str(value / 1000) + " MW")
    elif choice == 4:
        print(str(value) + " MW = " + str(value * 1000) + " kW")
    else:
        print("incorrect selection")


def per_capita():
    total = ask_number("Total amount: ")
    people = ask_number("Population: ")
    if people == 0:
        print("Population can't be 0")
        return
    print(str(total) + " / " + str(people))
    print("= " + str(total / people) + " per person")


def efficiency():
    useful = ask_number("Useful energy out: ")
    energy_in = ask_number("Energy in: ")
    if energy_in == 0:
        print("Energy in can't be 0")
        return
    result = useful / energy_in * 100
    print(str(useful) + " / " + str(energy_in) + " x 100")
    print("= " + str(round(result, 2)) + "%")


def calculators():
    print("1)Percent change\n2)Energy cost\n3)Power convert\n4)Per capita\n5)Efficiency")
    choice = ask_number(">Select: ")
    if choice == 1:
        percent_change()
    elif choice == 2:
        energy_cost()
    elif choice == 3:
        power_convert()
    elif choice == 4:
        per_capita()
    elif choice == 5:
        efficiency()
    else:
        print("incorrect selection")
    input("")


# ----------------------------
# MAIN MENU
# ----------------------------

SECTIONS = [
    ("CONVERSIONS", CONVERSIONS),
    ("PERCENTAGES", PERCENTAGES),
    ("CHEMISTRY", CHEMISTRY),
    ("ORDERED LISTS", ORDERED),
]

quit_program = False
while quit_program == False:
    print("")
    print("1)Conversions\n2)Percentages\n3)Chemistry\n4)Ordered lists")
    print("5)Full table\n6)Calculators\n7)Quit")

    try:
        selection = int(input(">Select: "))
    except ValueError:
        print("incorrect selection")
        continue

    if selection >= 1 and selection <= 4:
        # Menu numbers 1-4 line up with SECTIONS[0] to SECTIONS[3].
        chosen = SECTIONS[selection - 1]
        show_section(chosen[0], chosen[1])
    elif selection == 5:
        show_table(SECTIONS)
    elif selection == 6:
        calculators()
    elif selection == 7:
        quit_program = True
    else:
        print("incorrect selection")