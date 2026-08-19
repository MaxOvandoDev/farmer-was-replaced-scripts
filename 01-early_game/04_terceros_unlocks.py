# FASE 3: Asignación de cultivos por coordenadas Y (1x3)
while True:
    if can_harvest():
        harvest()
    
    if get_pos_y() == 1:
        plant(Entities.Bush)
    elif get_pos_y() == 2:
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Carrot)

    move(North)