from Navegacion import *
from Utilidades import *

def farm_grass(coords):
	for x, y in coords:
		go_to(x, y)
		safe_water()
		safe_plant()
		ensure_grassland()

def farm_wood(coords):
	for x, y in coords:
		go_to(x, y)
		safe_water()
		if (x + y) % 2 == 0:
			safe_plant_type(Entities.Tree)
		else:
			safe_plant_type(Entities.Bush)

def farm_carrots(coords):
	cost = get_cost(Entities.Carrot)
	cost_hay = cost[Items.Hay]
	cost_wood = cost[Items.Wood]
	for x, y in coords:
		if num_items(Items.Hay) < cost_hay or num_items(Items.Wood) < cost_wood:
			return False
		go_to(x, y)
		ensure_soil()
		safe_water()
		safe_plant_type(Entities.Carrot)
		
	return True
	
def farm_sunflower(coords):
	cost = get_cost(Entities.Sunflower)
	cost_carrot = cost[Items.Carrot]
	
	for x, y in coords:
		if num_items(Items.Carrot) < cost_carrot:
			return False
		go_to(x, y)
		ensure_soil()
		safe_water()
		safe_plant_type(Entities.Sunflower)

	petals_map = {}
	for p in range(15, 6, -1):
		petals_map[p] = []

	for x, y in coords:
		go_to(x, y)
		p_count = measure()
		if p_count != None and p_count in petals_map:
			petals_map[p_count].append((x, y))

	for p_count in range(15, 6, -1):
		target_coords = petals_map[p_count]
		
		for x, y in target_coords:
			go_to(x, y)
			if can_harvest():
				harvest()

	return True

def farm_giant_pumpkins_fast(coords):
	cost = get_cost(Entities.Pumpkin)
	cost_carrot = cost[Items.Carrot]
	pending = list(coords)

	# 1. Siembra
	for x, y in pending:
		if num_items(Items.Carrot) < cost_carrot:
			return False
		go_to(x, y)
		ensure_soil()
		safe_water()
		safe_fertilize() 
		safe_plant_type(Entities.Pumpkin)

	# 2. Monitoreo y Aceleración con Fertilizante
	while len(pending) > 0:
		still_pending = []
		for x, y in pending:
			go_to(x, y)
			
			if get_entity_type() != Entities.Pumpkin:
				safe_plant_type(Entities.Pumpkin)
				still_pending.append((x, y))
			elif not can_harvest():
				safe_water()
				safe_fertilize()  # <--- Acelera 2 segundos por uso
				still_pending.append((x, y))
				
		pending = still_pending

	# 3. Cosecha del Bloque Fusionado
	go_to(0, 0)
	harvest()
	return True

def farm_cactus(coords):
	size = get_world_size()
	cost = get_cost(Entities.Cactus)
	cost_carrot = cost[Items.Pumpkin]

	# 1. FASE DE SIEMBRA
	for x, y in coords:
		if num_items(Items.Carrot) < cost_carrot:
			return False
		go_to(x, y)
		ensure_soil()
		safe_water()
		safe_plant_type(Entities.Cactus)

	# 2. ESPERA DE CRECIMIENTO
	for x, y in coords:
		go_to(x, y)
		while not can_harvest():
			safe_water()

	# 3. ORDENAMIENTO BUBBLE SORT DE MATRIZ
	# Ordenar Filas (Eje X: De Oeste a Este)
	for y in range(size):
		for i in range(size):
			for x in range(size - 1):
				go_to(x, y)
				if measure() > measure(East):
					swap(East)

	# Ordenar Columnas (Eje Y: De Sur a Norte)
	for x in range(size):
		for i in range(size):
			for y in range(size - 1):
				go_to(x, y)
				if measure() > measure(North):
					swap(North)

	# 4. COSECHA EN CADENA (Recompensa n^2)
	go_to(0, 0)
	harvest()
	return True

def farm_dinosaur_bones(coords):
	clear()
	size = get_world_size()
	cost = get_cost(Entities.Apple)
	cost_cactus = cost[Items.Cactus]

	if num_items(Items.Cactus) < cost_cactus:
		return False

	# 1. Posicionar al dron en (0,0) antes de iniciar
	go_to(0, 0)

	# 2. Equipar el sombrero para arrancar el minijuego
	change_hat(Hats.Dinosaur_Hat)

	# 3. Bucle en Ciclo Hamiltoniano
	game_running = True
	while game_running:
		# A. Subir por la columna 0 hasta el extremo Norte
		while get_pos_y() < size - 1:
			if not move(North):
				game_running = False
				break
		
		if not game_running:
			break

		# B. Moverse a la derecha para iniciar el patrón en zigzag descendente/ascendente
		if not move(East):
			break

		# C. Recorrer el resto de la grilla (Columnas 1 a N-1)
		# El dron desciende por x=1..N-1 y serpentea
		for y in range(size - 1, -1, -1):
			if y % 2 == (size - 1) % 2:
				# Ir hacia la derecha (East) hasta el borde
				while get_pos_x() < size - 1:
					if not move(East):
						game_running = False
						break
			else:
				# Ir hacia la izquierda (West) hasta x = 1 (sin tocar x = 0)
				while get_pos_x() > 1:
					if not move(West):
						game_running = False
						break
			
			if not game_running:
				break

			# Bajar una fila si no estamos en la base (y = 0)
			if y > 0:
				if not move(South):
					game_running = False
					break

		if not game_running:
			break

		# D. Regresar a la columna 0 para cerrar el ciclo
		if not move(West):
			break

		# Verificar si nos quedamos sin cactus para la siguiente manzana
		if num_items(Items.Cactus) < cost_cactus:
			break

	# 4. Desequipar para cosechar los huesos (Items.Bone = n^2)
	change_hat(Hats.Straw_Hat)
	return True

def solve_maze_dfs(visited, directions, rev_directions):
	if get_entity_type() == Entities.Treasure:
		harvest()
		return True

	curr_pos = (get_pos_x(), get_pos_y())
	visited.add(curr_pos)

	for i in range(4):
		direction = directions[i]
		reverse_dir = rev_directions[i]

		if can_move(direction):
			# Calcular la posición adyacente
			nx, ny = curr_pos[0], curr_pos[1]
			if direction == North: 
				ny += 1
			elif direction == South: 
				ny -= 1
			elif direction == East: 
				nx += 1
			elif direction == West: 
				nx -= 1

			# Si la casilla no ha sido visitada, avanzamos
			if (nx, ny) not in visited:
				move(direction)
				if solve_maze_dfs(visited, directions, rev_directions):
					return True
				# Backtracking: regresar si el camino fue un callejón sin salida
				move(reverse_dir)

	return False

def farm_maze(coords):
	# 1. Calcular el costo exacto de sustancia rara
	substance_needed = get_world_size() * (2 ** (num_unlocked(Unlocks.Mazes) - 1))
	
	if num_items(Items.Weird_Substance) < substance_needed:
		return False

	# 2. Plantar el arbusto inicial e invocar el laberinto
	go_to(0, 0)
	if get_ground_type() != Grounds.Grassland:
		till() # Asegurar terreno si es necesario
	plant(Entities.Bush)
	
	use_item(Items.Weird_Substance, substance_needed)

	# 3. Estructuras para la resolución DFS
	directions = [North, East, South, West]
	rev_directions = [South, West, North, East]
	visited = set()

	# 4. Resolver y Cosechar Tesoro
	solve_maze_dfs(visited, directions, rev_directions)
	return True