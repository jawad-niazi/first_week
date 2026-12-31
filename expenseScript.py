def calculate_expense(filename):

    total=0
    byCategory={}

    with open(filename,"r") as file:
        for line in file:
            line=line.strip()
            if not line :
                continue 

            parts=line.split(",") 
            category=parts[0].strip()
            try:
                amount=float(parts[1].strip())
            except ValueError:
                print("wrong value here:"+line)
                continue
            total += amount
            byCategory[category]=byCategory.get(category,0) + amount

    print(total)
    print(byCategory)
            
calculate_expense("data.txt")            