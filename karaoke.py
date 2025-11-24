import time
import sys

lyrics = """
Rang aggey naalon pehlaan vadh dikhan lagge ne
Kivein sohne hona supne ve sikhan lagge ne
Pehlaan horaan baare likhde si gallan jo
Hun gaane tere mere utte likhan lagge ne
Tu haseen tera naam haseen ae
Tere ishq da jaam haseen ae
Subha haseen meri shaam haseen ae
Eh be-matlabi zindagi
Jado di tere naam haseen ae
Tere ishq da jaam haseen ae
Subha haseen meri shaam haseen ae
Eh be-matlabi zindagi
Jado di tere naam haseen ae
"""

lines = lyrics.strip().split("\n")   # split lines

for line in lines:
    words = line.split()
    for w in words:
        sys.stdout.write(f"\033[32m{w}\033[0m ")   # print one word
        sys.stdout.flush()
        time.sleep(0.25)
    print()   # move to next line after finishing a line
    time.sleep(0.2)
