import ast

with open("input.txt", 'r') as f:
    lines = [line.strip() for line in f]

#Parte 1
def memory_length(s):
    #Usa parser de python para interpretacion de literal
    return len(ast.literal_eval(s))

total_code = sum(len(s) for s in lines)
total_memory = sum(memory_length(s) for s in lines)

print("Parte 1 - Diferencia total: ", total_code - total_memory)


#Parte 2
def encode(s):
    #"Escapar comillas y backlashes"
    escaped = s.replace("\\", "\\\\").replace('"', '\\"')
    #Agregar comillas alrededor
    return f"\"{escaped}\""

total_encoded = sum(len(encode(s)) for s in lines)

print("Parte 2 - Diferencia total: ", total_encoded - total_code)