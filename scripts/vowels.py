# Write the solution for "Filter Vowels".
import re
import os
import shutil
def task3():
    vowels = 0
    with open('../inputs/vowels.txt') as f:
        for line in f:
            vowels += len(re.findall('[aeiou]', line, re.IGNORECASE))
    os.makedirs("../outputs", exist_ok=True)
    shutil.copy("../inputs/vowels.txt", f"../outputs/vowels-{vowels}.txt")

if __name__ == '__main__':
    task3()