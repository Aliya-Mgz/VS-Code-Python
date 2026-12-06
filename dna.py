import csv

database = []
with open("small.csv") as file:
    reader = csv.DictReader(file)
    str_patterns = reader.fieldnames[1:]
    for row in reader:
        database.append(row)


with open("dna.txt") as file:
    dna = file.read().strip()

max_counts = {}

for pattern in str_patterns:
    longest_run = 0
    pattern_len = len(pattern)

    for i in range(len(dna)):
        count = 0
    
        while dna[i + count * pattern_len : i + (count + 1) * pattern_len] == pattern:
            count += 1
        
        if count > longest_run:
            longest_run = count

    max_counts[pattern] = longest_run

for person in database:
    match = True
    for pattern in str_patterns:
        if int(person[pattern]) != max_counts[pattern]:
            match = False
            break
    
    if match:
        print(person["name"])
        break
else:
    print("No match")