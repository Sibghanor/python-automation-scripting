import os

count_errors=0
file="log.txt"

with open("log.txt") as file, open("erro.txt") as out:
    for line in file:
        if "error" in line.lower():
            count_errors+=1
            out.write(line)
            print(line.strip())
print(f"\nTotal Errors: {count_errors}")

if count_errors > 3:
    print("ALERT: Possible brute force attack")