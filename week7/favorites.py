import csv

#"r" means to read the file
with open("favorites.csv", "r") as file:
    # csv.DictReader is to find in the files the "," so it is possible to separate the data
    reader = csv.DictReader(file)

    # variable that calls an dictionary
    counts = {}

    #Here will print the information in the second column
    for row in reader:
        favorite = row["code"]
        #favorite will be an index, count will be the qty for that index, like every time appears 
        #a language the position in the list of that lenguage will have the value increase by one
        if favorite not in counts:
            counts[favorite] = 0
        counts[favorite] += 1
        
for favorite in sorted(counts, key=counts.get, reverse=True):
    print(favorite, counts[favorite])