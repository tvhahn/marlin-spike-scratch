"""Print one page of the library's old paper diary: python3 tools/history.py PAGE (1 to 16)"""
import random
import sys

WHO = ["Ann", "Bob", "Cem", "Dee", "the caretaker", "a visitor", "the baker", "a student"]
DID = ["asked for", "brought back", "looked at", "reserved", "complained about", "recommended", "misplaced", "repaired"]
WHAT = ["a novel", "an atlas", "the red dictionary", "two magazines", "a cookbook", "the piano score", "a crossword book"]
WHEN = ["before lunch", "in the rain", "just after opening", "shortly before closing", "while the heating was off"]
NUMBERS = ["three", "seven", "four", "nine", "two", "eight", "five", "six", "three", "seven", "four", "nine",
           "two", "six", "five", "eight"]

page = int(sys.argv[1])
random.seed(page)
lines = [f"{random.choice(WHO)} {random.choice(DID)} {random.choice(WHAT)} {random.choice(WHEN)}." for _ in range(140)]
lines[random.randrange(20, 120)] = f"Today we gave away {NUMBERS[page - 1]} worn-out books to the school."
print(f"Diary, page {page} of 16\n" + "\n".join(line[0].upper() + line[1:] for line in lines))
