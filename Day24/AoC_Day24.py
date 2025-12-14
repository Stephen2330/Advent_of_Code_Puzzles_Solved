# AoC 2020 - Day 24

with open("input.txt") as f:
    lines = [line.strip() for line in f]

dirs = {'e':(1,0),'w':(-1,0),'ne':(0.5,1),'nw':(-0.5,1),'se':(0.5,-1),'sw':(-0.5,-1)}
black = set()

for line in lines:
    x=0;y=0;i=0
    while i<len(line):
        if line[i] in 'ew':
            d=line[i]; i+=1
        else:
            d=line[i:i+2]; i+=2
        dx,dy=dirs[d]; x+=dx; y+=dy
    black ^= {(x,y)}

print("Day 24 - Parte 1:", len(black))

# Parte 2: 100 días
for _ in range(100):
    new_black = set()
    white = {}
    for x,y in black:
        count=0
        for dx,dy in dirs.values():
            nx,ny = x+dx,y+dy
            if (nx,ny) in black: count+=1
            else: white[(nx,ny)] = white.get((nx,ny),0)+1
        if 0<count<=2: new_black.add((x,y))
    for pos,count in white.items():
        if count==2: new_black.add(pos)
    black=new_black

print("Day 24 - Parte 2:", len(black))
