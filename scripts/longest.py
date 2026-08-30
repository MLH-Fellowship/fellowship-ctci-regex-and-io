# Write the solution for "Longest Word".
import re


def task2(infile="../inputs/longest.txt", outfile="../outputs/longest.txt"):
    with open(infile, 'r', encoding='utf-8') as txtfile:
        text = txtfile.read()
    allWords = re.findall(r'\w+', text)
    if not allWords:
        return
    max_len = max(len(w) for w in allWords)
    longest_words = set(w for w in allWords if len(w) == max_len)
    pattern = r'\b(' + '|'.join(re.escape(w) for w in longest_words) + r')\b'
    modified_text = re.sub(pattern, r'**\1**', text)
    with open(outfile, 'w', encoding='utf-8') as out_file:
        out_file.write(modified_text)


if __name__ == "__main__":
    task2()
