from fractions import Fraction
def f(a, b):
    return Fraction(a, b)
# boolean = altijd true fase 
# Hoeveel zonen hebn je, hoeveel kinderen hebben je zonen 
# intelegee 
case = {
    "Echtgenoot": 1,
    "Echtgenote": 0,
    "Zonen": 2,
    "Dochters": 1,
    "Vader": 0,
    "Moeder": 1,
    "Opa van vaderskant": 1,
    "Oma": 1
}

deel = {}

def deel_partner(case, deel):
    kinderen_aanwezig = case["Zonen"] + case["Dochters"] > 0
    if case["Echtgenoot"] == 1:
        deel["Echtgenoot"] = f(1, 2) if kinderen_aanwezig else f(1, 2)

    if case["Echtgenote"] == 1:
        deel["Echtgenote"] = f(1, 8) if kinderen_aanwezig else f(1, 4)

def deel_kinderen(case, deel):
    if case["Zonen"] > 0:
        deel ["Kinderen_type"] = "asabah"
    elif case["Dochters"] == 1:
        deel["Dochters"] = f(1, 2)
    elif case["Dochters"] > 1:
        deel["Dochters"] = f(2, 3)


def berekende_erfenis(case):
    deel = {} 
    deel_partner(case, deel)
    deel_kinderen(case, deel)
    return deel 

resultaat = berekende_erfenis(case)

print("De erfenis wordt als volgt verdeeld:")
for erfgenaam, deel in resultaat.items():
    print(erfgenaam, ":", deel)

