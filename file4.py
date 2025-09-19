import random

def treasure_hunt():
    items = ["Stone", "Trap", "Empty", "Treasure"]
    print("Treasure Hunt Started! There are 10 boxes to open...\n")
    for box in range(1,11):
        item=random.choice(items)
        print("box",box,item)
        if item == "Trap":
            print("oh on its a trap skip the box")
            continue
        if item == "Empty":
           pass
        if item == "Treasure":
            print("you found the treasure game over") 
            break
    else:
        print("you opened all boxes but no treasure was found")

treasure_hunt()
