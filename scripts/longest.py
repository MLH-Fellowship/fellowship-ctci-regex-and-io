# Write the solution for "Longest Word".
def task2(infile="../inputs/longest.txt", outfile="../outputs/longest.txt"):
    with open(infile) as txtfile:
        lines = txtfile.readlines()

    bigLine = ""
    for line in lines:
        words = line.split(" ")
        maxLine = ""
        for l in words:
            if len(l) > len(maxLine):
                maxLine = l
        if len(maxLine) > len(bigLine):
            bigLine = maxLine

    longestLen = len(bigLine)

    boldedLines = []
    for line in lines:
        words = line.split(" ")
        for i, word in enumerate(words):
            if len(word) == longestLen:
                words[i] = "**" + word + "**"
        boldedLines.append(" ".join(words))

    with open(outfile, "w") as out:
        out.writelines(boldedLines)


if __name__ == "__main__":
    task2()
