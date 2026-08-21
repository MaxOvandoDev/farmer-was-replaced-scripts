def go_to(tx, ty):
	size = get_world_size()
	
	# --- EJE X ---
	x = get_pos_x()
	east = (tx - x) % size
	west = (x - tx) % size
	
	if east <= west:
		for _ in range(east):
			move(East)
	else:
		for _ in range(west):
			move(West)

	# --- EJE Y ---
	y = get_pos_y()
	north = (ty - y) % size
	south = (y - ty) % size
	
	if north <= south:
		for _ in range(north):
			move(North)
	else:
		for _ in range(south):
			move(South)

def go_home():
	go_to(0, 0)