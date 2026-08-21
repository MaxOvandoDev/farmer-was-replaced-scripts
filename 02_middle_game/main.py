from Utilidades import *
from Farmeo_Basico import *
from Navegacion import *

# --- UMBRALES DE HISTERESIS ---
STOCK_MIN_BASE = 100000
STOCK_MAX_BASE = 120000

POWER_MIN = 2000
POWER_MAX = 10000

GOLD_MIN = 10000
GOLD_MAX = 50000

# Banderas de estado
farming_grass = False
farming_wood = False
farming_power = False
farming_carrots = False
farming_gold = False

coords = get_full_grid_coords()

def smart_farm():
	global farming_grass
	global farming_wood
	global farming_power
	global farming_carrots
	global farming_gold
	
	hay = num_items(Items.Hay)
	wood = num_items(Items.Wood)
	carrots = num_items(Items.Carrot)
	power = num_items(Items.Power)
	gold = num_items(Items.Gold)

	# Evaluadores de Histeresis
	if hay < STOCK_MIN_BASE: 
		farming_grass = True
	elif hay >= STOCK_MAX_BASE:
		farming_grass = False

	if wood < STOCK_MIN_BASE: 
		farming_wood = True
	elif wood >= STOCK_MAX_BASE: 
		farming_wood = False

	if power < POWER_MIN: 
		farming_power = True
	elif power >= POWER_MAX: 
		farming_power = False

	if carrots < STOCK_MIN_BASE: 
		farming_carrots = True
	elif carrots >= STOCK_MAX_BASE: 
		farming_carrots = False

	if gold < GOLD_MIN: 
		farming_gold = True
	elif gold >= GOLD_MAX: 
		farming_gold = False

	# PRIORIDADES
	if farming_power:
		if carrots >= 100:
			farm_sunflower(coords)
			return

	if farming_grass:
		farm_grass(coords)
		return

	if farming_wood:
		farm_wood(coords)
		return   

	if farming_carrots:
		farm_carrots(coords)
		return

	# Prioridad: Recolectar Oro mediante Laberintos
	if farming_gold:
		farm_maze(coords)
		return

	# Producción Avanzada
	farm_giant_pumpkins(coords)

# Una vez finalizada la ronda paralela, continúa el flujo del dron principal
while True:
	smart_farm()