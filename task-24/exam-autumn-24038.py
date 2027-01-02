from re import *
with open(r'./task-files/24038.txt') as file:
    data = file.readline()

pattern = '[1-9A-D][0-9A-D]*[24680AC]'

matches = [match.group() for match in finditer(pattern,data)]
print(len(max(matches, key=len)))