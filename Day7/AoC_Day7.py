import re

#Parseo input
def parse_instruction(line):
    left, target = line.split(" -> ")
    parts = left.split()

    #Tipos de instrucciones
    #Asignación directa "123" -> x o "lx" -> a
    #Unaria: "NOT lx" -> y
    #Binaria: "x AND y" -> d

    if len(parts) == 1:
        #Assign
        return(target, ("ASSIGN", parts[0]))
    elif len(parts) == 2:
        #NOT x
        return(target, ("NOT", parts[1]))
    elif len(parts) == 3:
        #x AND y
        left, op, right = parts
        return(target, (op, left, right))
    else:
        raise ValueError("Formato de instrucción no reconocido: " + line)
    
#Evaluación recursiva (memo)
def evaluate(wire, wires, memo):
    #Si numero es 
    if wire.isdigit():
        return int(wire)
    #Si ya resolvimos, devolver memo
    if wire in memo:
        return memo[wire]
    op = wires[wire]

    if op[0] == "ASSIGN":
        val = evaluate(op[1], wires, memo)
    elif op[0] == "NOT":
        val = ~evaluate(op[1], wires, memo) & 0xFFFF   # 16-bit
    elif op[0] == "AND":
        val = evaluate(op[1], wires, memo) & evaluate(op[2], wires, memo)
    elif op[0] == "OR":
        val = evaluate(op[1], wires, memo) | evaluate(op[2], wires, memo)
    elif op[0] == "LSHIFT":
        val = (evaluate(op[1], wires, memo) << int(op[2])) & 0xFFFF
    elif op[0] == "RSHIFT":
        val = (evaluate(op[1], wires, memo) >> int(op[2])) & 0xFFFF
    else:
        raise ValueError("Operación no reconocida: " + op[0])
    
    memo[wire] = val
    return val

#Parte 1
with open("input.txt") as f:
    lines = [line.strip() for line in f]

#Dict: wire -> instruccion
wires = {}
for line in lines:
    target, instr = parse_instruction(line)
    wires[target] = instr

#Calcular señal 'a'
memo = {}
value_a_part1 = evaluate("a", wires, memo)

print("parte 1 - Señal en a: ", value_a_part1)


#Parte 2
#Reiniciar memo
memo = {}

#Sobreescribir b con valor obtenido en parte 1
wires["b"] = ("ASSIGN", str(value_a_part1))

#Recalcular valor de a
value_a_part2 = evaluate("a", wires, memo)

print("Parte 2 - Señal en a: ", value_a_part2)

