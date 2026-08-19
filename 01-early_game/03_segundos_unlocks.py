# FASE 2: Cosecha y re-siembra de arbustos
while True:
    if can_harvest():
        harvest()
    else:
        plant(Entities.Bush)
        move(North)