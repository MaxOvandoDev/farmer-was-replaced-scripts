def get_full_grid_coords():
	size = get_world_size()
	coords = []
	for x in range(size):
		for y in range(size):
			coords.append((x, y))
	return coords

def safe_plant_type(entity_type):
	safe_plant()
	plant(entity_type)

def safe_plant():
	if can_harvest():
		harvest()

def safe_water():
	if num_unlocked(Unlocks.Watering) == 0:
		return
	if num_items(Items.Water) > 0 and get_water() < 0.7:
		use_item(Items.Water)
		
def ensure_grassland():
	if get_ground_type() != Grounds.Grassland:
		till()
		
def ensure_soil():
	if get_ground_type() != Grounds.Soil:
		till()

def safe_fertilize():
	if num_unlocked(Unlocks.Fertilizer) > 0 and num_items(Items.Fertilizer) > 0:
		use_item(Items.Fertilizer)
		
def safe_cure():
	if num_items(Items.Weird_Substance) > 0:
		use_item(Items.Weird_Substance)