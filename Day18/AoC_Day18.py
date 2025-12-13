#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict, deque

prog = [line.split() for line in Path("input.txt").read_text().strip().splitlines()]

def val(x, regs):
    try:
        return int(x)
    except:
        return regs[x]

# ---------- Parte 1 ----------
regs = defaultdict(int)
last = 0
ip = 0

while 0 <= ip < len(prog):
    inst = prog[ip]
    op = inst[0]

    if op == 'snd':
        last = val(inst[1], regs)
        ip += 1

    elif op == 'set':
        regs[inst[1]] = val(inst[2], regs)
        ip += 1

    elif op == 'add':
        regs[inst[1]] += val(inst[2], regs)
        ip += 1

    elif op == 'mul':
        regs[inst[1]] *= val(inst[2], regs)
        ip += 1

    elif op == 'mod':
        regs[inst[1]] %= val(inst[2], regs)
        ip += 1

    elif op == 'rcv':
        if val(inst[1], regs) != 0:
            print("Parte 1:", last)
            break
        ip += 1

    elif op == 'jgz':
        if val(inst[1], regs) > 0:
            ip += val(inst[2], regs)
        else:
            ip += 1


# ---------- Parte 2 ----------
def run_duet(prog):
    regs = [defaultdict(int), defaultdict(int)]
    regs[0]["p"] = 0
    regs[1]["p"] = 1

    queues = [deque(), deque()]
    ips = [0, 0]
    waiting = [False, False]
    sent_count_1 = 0

    while True:
        progressed = [False, False]

        for pid in (0, 1):
            if not (0 <= ips[pid] < len(prog)):
                waiting[pid] = True
                continue

            inst = prog[ips[pid]]
            op = inst[0]

            if op == 'snd':
                val_out = val(inst[1], regs[pid])
                queues[1 - pid].append(val_out)
                ips[pid] += 1
                progressed[pid] = True
                if pid == 1:
                    sent_count_1 += 1

            elif op == 'set':
                regs[pid][inst[1]] = val(inst[2], regs[pid])
                ips[pid] += 1
                progressed[pid] = True

            elif op == 'add':
                regs[pid][inst[1]] += val(inst[2], regs[pid])
                ips[pid] += 1
                progressed[pid] = True

            elif op == 'mul':
                regs[pid][inst[1]] *= val(inst[2], regs[pid])
                ips[pid] += 1
                progressed[pid] = True

            elif op == 'mod':
                regs[pid][inst[1]] %= val(inst[2], regs[pid])
                ips[pid] += 1
                progressed[pid] = True

            elif op == 'rcv':
                if queues[pid]:
                    regs[pid][inst[1]] = queues[pid].popleft()
                    ips[pid] += 1
                    progressed[pid] = True
                    waiting[pid] = False
                else:
                    waiting[pid] = True

            elif op == 'jgz':
                if val(inst[1], regs[pid]) > 0:
                    ips[pid] += val(inst[2], regs[pid])
                else:
                    ips[pid] += 1
                progressed[pid] = True

        # Si ambos están esperando y nadie avanzó → deadlock
        if all(waiting) and not any(progressed):
            return sent_count_1


print("Parte 2:", run_duet(prog))
