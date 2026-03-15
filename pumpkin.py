from utils import *

def multi_pumpkin(limit):
	global SIZE
	if num_items(Items.Pumpkin) >= limit:
		return
	
	quick_print('multi_pumpkin: ' + str(limit))
	set_world_size(0)
	
	SIZE = get_world_size()
	try_power()
	moveToPos(0, 0, SIZE, True)
	
	for_all_row_limit_drone(_reset)
	for_each_col_for = create_for_each_for(North)

	while num_items(Items.Pumpkin) < limit:
		try_power()
		moveToPos(0, 0, SIZE, True)
		for_each_col_for(_action)
		harvest()

def get_pumpkin(limit, fertilize=False):
	if num_items(Items.Pumpkin) >= limit:
		return
	set_world_size(0)
	world_size = get_world_size()
	quick_print('get_pumpkin: ' + str(limit))
	try_power()

	def plant_pumpkin(f=fertilize):
		if get_ground_type() != Grounds.Soil:
			till()
		if can_harvest():
			harvest()
		plant(Entities.Pumpkin)
		try_watering()
		if f:
			try_fertilize()
		try_power(30)
	
	def replant_dead_pumpkins():
		# 直接逐列逐行補種，直到全部都活
		while True:
			all_alive = True
			for i in range(world_size):
				for j in range(world_size):
					moveToPos(i, j, world_size, True)
					if get_entity_type() != Entities.Pumpkin:
						plant_pumpkin(fertilize)
						all_alive = False
					elif not can_harvest():
						all_alive = False
			if all_alive:
				break

	while num_items(Items.Pumpkin) < limit:
		if not has_resources(Entities.Pumpkin):
			break
		plantGridSingleDrone(world_size, plant_pumpkin)
		replant_dead_pumpkins()
		harvest()

def _reset():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Pumpkin)
	try_watering()

def _action():
	y = get_pos_y()
	row = []

	# First check: fill with failed pumpkin positions
	for x in range(SIZE):
		if not is_or_plant(Entities.Pumpkin):
			row.append(get_pos_x())
		move(East)
	try_power()
	while len(row) > 0:
		x = row.pop(0)
		go_to(x, y)
		if not is_or_plant(Entities.Pumpkin):
			row.append(x)
	return True

if __name__ == "__main__":
	set_world_size(10)
	multi_pumpkin(100000000000)
	while True:
		pass