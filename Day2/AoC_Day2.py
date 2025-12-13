def parse_dimensions(line):
    """Convierte 'L*W*H en enteros (L, W, H) """
    return tuple(map(int, line.strip().split('x')))

def paper_needed(l, w, h):
    """Calcula papel necesario para caja"""
    sides = [l*w, w*h, h*l]
    return 2*sum(sides) + min(sides) #2*l*w + 2*w*h + 2*h*l + área del lado más pequeño

def ribbon_needed(l, w, h):
    """Calcula cinta necesaria"""
    perimeters = [2*(l+w), 2*(w+h), 2*(h+l)]
    return min(perimeters) + l*w*h #Perimetro lado más pequeño + volumen

#Input
with open('input.txt', 'r')as f:
    lines = f.readlines()

#Inicializar totales
total_paper = 0
total_ribbon = 0

for line in lines:
    l, w, h = parse_dimensions(line)
    total_paper += paper_needed(l, w, h)
    total_ribbon += ribbon_needed(l, w, h)


print("Parte 1 - Papel total: ", total_paper)
print("Parte 2 - Cinta total: ", total_ribbon)
