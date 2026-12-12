with open(r'../task-files/24_1273.txt') as file:
    data = file.readline()

data = data.replace('XYZ', '** **')
data = data.split()
print(len(max(data, key=len)))