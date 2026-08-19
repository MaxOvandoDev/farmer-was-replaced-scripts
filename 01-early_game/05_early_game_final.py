# FASE 4: Bot modular completo para grilla 3x3 con riego y navegación
def moving():
    if get_pos_x() == get_world_size() - 1:
        move(North)
    move(East)

def watering():
    if get_water() < 0.5 and num_items(Items.Water_Bucket) > 0:
        use_item(Items.Water_Bucket)

while True:
    if can_harvest():
        harvest()

    y = get_pos_y()
    if y == 0:
        plant(Entities.Grass)
    elif y == 1:
        plant(Entities.Bush)
    elif y == 2:
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Carrot)

    watering()
    moving()