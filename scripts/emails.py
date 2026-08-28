# Write the solution for "New Emails".
import csv
import os
import re

def task1():
    reggie = r"@gmail\.com$"
    os.makedirs(os.path.dirname("../outputs/emails.csv"), exist_ok=True)
    with open("../inputs/emails.csv", newline="") as infile, open("../outputs/emails.csv", "w", newline="") as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        for row in reader:
            name, email = row[0], row[1]
            if re.search(reggie, email) is not None:
                email = re.sub(reggie, "@mlh.io", email)
            writer.writerow([name, email])


if __name__ == "__main__":
    task1()