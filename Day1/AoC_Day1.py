with open('input.txt', 'r') as f:
    data = f.read().strip() #Elimina saltos de linea

#Part 1
floor = 0
for char in data:
    if char == '(':
        floor += 1
    elif char == ')':
        floor -=1

print("Parte 1, piso final: ", floor)


#Part 2
floor = 0
for i, char in enumerate(data, start=1): #Posición desde 1 hasta i
    if char == '(':
        floor += 1
    elif char == ')':
        floor -=1
    if floor == -1:
        print("Parte 2, posición del primer sótano: ", i)
        break