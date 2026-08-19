# FASE 1: Recorrido vertical inicial en grilla 1x3
while True:
    if can_harvest():
        harvest()
    else:
        move(North)