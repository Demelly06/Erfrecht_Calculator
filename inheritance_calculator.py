from fractions import Fraction
from vragenlijst import collect_family_data

def calculate_inheritance(family):
    inhertitance = {} 

    # Erfende nakomelingen aanwezig?
    children_present = (family['children']['sons'] +
                        family['children']['daughters'] +
                        family['children']['total_grandsons_via_sons'] + 
                        family['children']['total_granddaughters_via_sons']) > 0
    male_children_present = (family['children']['sons'] + 
                             family['children']['total_grandsons_via_sons']) > 0
    female_children_present = (family['children']['daughters'] + 
                               family['children']['total_granddaughters_via_sons']) > 0
    siblings_present = (family['siblings']['brothers'] + family['siblings']['sisters']) > 0
    
    # Echtgenoot/echtgenote
    if family.get('echtgenoot') is not None:
        inhertitance['echtgenoot'] = Fraction(1, 4) if children_present else Fraction(1, 2)
    elif family.get('echtgenote') is not None:
        inhertitance['echtgenote'] = Fraction(1, 8) if children_present else Fraction(1, 4)

    # Ouders
    if family['parents']['father_alive']:
        inhertitance['father'] = Fraction(1, 6) if male_children_present else female_children_present Fraction(1, 6)  
        else Fraction(1, 3)
    if family['parents']['mother_alive']:
        inhertitance['mother'] = Fraction(1, 6) 
        if children_present 
        or (family['siblings']['brothers'] + family['siblings']['sisters']) >1 else Fraction(1, 3) // umariyyatayn toevoegen

    # Grootouders
    if family['parents']['father_alive'] == False:
        if family['parents']['paternal_grandfather_alive']:
            inhertitance['paternal_grandfather'] = Fraction(