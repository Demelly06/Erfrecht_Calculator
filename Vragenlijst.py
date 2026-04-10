def question_yes_no(question):
    while True:
        answer = input(question + " (j/n): ").strip().lower()
        if answer in ["j", "n"]:
            return answer == 'j'
        print("typ j voor ja en n voor nee")

def collect_family_data(): 
    family = {} 

    #1. Erflater
    family['deceased_male'] = question_yes_no("Was de erflater een man?")

    #2 Huwelijk
    if family["deceased_male"]:
        family['deceased_married'] = question_yes_no("Was de erflater getrouwd?")
        family['echtgenote'] = {} if family['deceased_married'] else None

    else:
        family['deceased_married'] = question_yes_no("Was de erflater getrouwd?")
        family['echtgenoot'] = {} if family['deceased_married'] else None

    #3. Ouders
    family['parents'] = {}
    family['parents']['father_alive'] = question_yes_no("Is de vader van de erflater nog in leven?")
    if not family['parents']['father_alive']:
        family['parents']['paternal_grandfather_alive'] = question_yes_no("Is de opa van vaderskant nog in leven?")
    family['parents']['mother_alive'] = question_yes_no("Is de moeder van de erflater nog in leven?")
    if not family['parents']['mother_alive']:
        family['parents']['maternal_grandmother_alive'] = question_yes_no("Is de oma van moederskant nog in leven?")
        family['parents']['paternal_grandmother_alive'] = question_yes_no("Is de oma van vaderskant nog in leven?")

    #4. Kinderen
    family['children'] = {}
    family['children']['sons'] = int(input("Hoeveel zonen heeft de erflater?"))
    family['children']['daughters'] = int(input("Hoeveel dochters heeft de erflater?"))

    #5. Kleinkinderen
    total_grandsons_via_sons = 0
    total_granddaughters_via_sons = 0

    for i in range(1, family['children']['sons']+1):
        print(f"Zoon {i}:")
        sons_of_son = int(input(f"Hoeveel zonen heeft zoon {i}?"))
        daughters_of_son = int(input(f"Hoeveel dochters heeft zoon {i}?"))
        total_grandsons_via_sons += sons_of_son
        total_granddaughters_via_sons += daughters_of_son
    
    family['children']['total_grandsons_via_sons'] = total_grandsons_via_sons
    family['children']['total_granddaughters_via_sons'] = total_granddaughters_via_sons
    
    family['siblings'] = {}
    family['siblings']['brothers'] = int(input("Hoeveel broers heeft de erflater?"))
    family['siblings']['sisters'] = int(input("Hoeveel zusters heeft de erflater?"))

    return family 

def main():
    print("=== Islamitisch Erfrecht Vragenlijst ===\n")
    family_data = collect_family_data()
    print("\nFamiliegegevens verzameld:")
    print(family_data)

if __name__ == "__main__":
    main()
