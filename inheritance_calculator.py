from fractions import Fraction
from vragenlijst import collect_family_data

def calculate_inheritance(family):
    inheritance = {} 

    # Erfende nakomelingen aanwezig?
    children_present = (family['children']['sons'] +
                        family['children']['daughters'] +
                        family['children']['total_grandsons_via_sons'] + 
                        family['children']['total_granddaughters_via_sons']) > 0
    male_children_present = (family['children']['sons'] + 
                             family['children']['total_grandsons_via_sons']) > 0
    female_children_present = (family['children']['daughters'] + 
                               family['children']['total_granddaughters_via_sons']) > 0
    siblings = family.get('siblings', {})
    sisters = siblings.get('sisters', 0)
    brothers = siblings.get('brothers', 0)
    siblings_present = (sisters + brothers) > 0
    
    # Echtgenoot/echtgenote
    if family.get('echtgenoot') is not None:
        if children_present:
            inheritance['echtgenoot'] = Fraction(1, 4) 
        else:
            inheritance['echtgenoot'] = Fraction(1, 2)
    elif family.get('echtgenote') is not None:
        if children_present:
            inheritance['echtgenote'] = Fraction(1, 8)
        else:
            inheritance['echtgenote'] = Fraction(1, 4)

    # Ouders
    if family['parents']['father_alive']:
        if children_present:
            inheritance['father'] = Fraction(1, 6)
            if female_children_present and not male_children_present:
                inheritance['father_tasieb'] = True
        else:
            inheritance['father'] = Fraction(0)
            inheritance['father_tasieb'] = True

    elif family['parents']['paternal_grandfather_alive']:
        if children_present:
            inheritance['grandfather'] = Fraction(1, 6)
            if female_children_present and not male_children_present:
                inheritance['grandfather_tasieb'] = True
        else:
            inheritance['grandfather'] = Fraction(0)
            inheritance['grandfather_tasieb'] = True

    if family['parents']['mother_alive']:
        if children_present or siblings_present:
            inheritance['mother'] = Fraction(1, 6)
        if not children_present and not siblings_present:
            inheritance['mother'] = Fraction(1, 3)
        if not children_present and not siblings_present and not family['echtgenoot'] is None and not family['echtgenote'] is None:
            inheritance['mother_umariyyatayn'] = True
    elif family['parents']['maternal_grandmother_alive'] or family['parents']['paternal_grandmother_alive']:
        if children_present or siblings_present:
            inheritance['grandmothers'] = Fraction(1, 6)
        if not children_present and not siblings_present:
            inheritance['grandmothers'] = Fraction(1, 3)

    # Kinderen
    if family['children']['daughters'] == 1 and family['children']['sons'] == 0:
        inheritance['daughters'] = Fraction(1, 2)
    elif family['children']['daughters'] > 1 and family['children']['sons'] == 0:
        inheritance['daughters'] = Fraction(2, 3)
    elif family['children']['sons'] > 0:
        inheritance['daughters_tasieb'] = True 

    # Broers en zusters
    if male_children_present:
        inheritance['sisters'] = Fraction(0)
    elif family['siblings']['brothers'] > 0:
        inheritance['sisters_tasieb'] = True
    elif family['siblings']['brothers'] == 0 and family['siblings']['sisters'] == 1:
        inheritance['sisters'] = Fraction(1, 2)
    elif family['siblings']['brothers'] == 0 and family['siblings']['sisters'] > 1:
        inheritance['sisters'] = Fraction(2, 3)

    return inheritance

def main():
    print("=== Islamitisch Erfrecht Calculator ===\n")
    family_data = collect_family_data()
    inheritance = calculate_inheritance(family_data)

    print("\n=== Erfdeel Resultaten ===")
    for heir, share in inheritance.items():
        if isinstance(share, Fraction):
            print(f"{heir}: {share} van de erfenis")
        elif share is True:
            print(f"{heir}: krijgt tasieb (nog te berekenen)")

if __name__ == "__main__":
    main()