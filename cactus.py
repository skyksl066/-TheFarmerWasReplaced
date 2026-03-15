from utils import *

def get_cactus(limit):
	global SIZE
	if num_items(Items.Cactus) >= limit:
		return
	
	quick_print('get_cactus: ' + str(limit))
	set_world_size(0)

	SIZE = get_world_size()

	row_sort = _create_sorter(East)
	col_sort = _create_sorter(North)

	while num_items(Items.Cactus) < limit:
		# 種植與澆水
		for i in range(SIZE):
			for j in range(SIZE):
				moveToPos(i, j, SIZE, True)
				if get_ground_type() != Grounds.Soil:
					till()
				if can_harvest():
					harvest()
				try_watering()
				plant(Entities.Cactus)
		moveToPos(0, 0, SIZE, True)
		# 對每一 row 跑一次 row_sort
		for i in range(SIZE):
			moveToPos(0, i, SIZE, True)
			row_sort()
		moveToPos(0, 0, SIZE, True)
		# 對每一 col 跑一次 col_sort
		for j in range(SIZE):
			moveToPos(j, i, SIZE, True)
			col_sort()
		# 收割
		harvest()

def multi_cactus(limit=1000):
	global SIZE
	if num_items(Items.Cactus) >= limit:
		return
	
	quick_print('multi_carrot: ' + str(limit))
	set_world_size(max_world_size())

	SIZE = get_world_size()
	try_power()
	moveToPos(0, 0, SIZE, True)

	for_all_row_limit_drone(_reset)
	row_sort = _create_sorter(East)
	col_sort = _create_sorter(North)
	for_each_row_for = create_for_each_for(North)
	for_each_col_for = create_for_each_for(East)
	
	while num_items(Items.Cactus) < limit:
		home()
		for_each_row_for(row_sort)
		home()
		for_each_col_for(col_sort)
		harvest()
		for_all_row_limit_drone(_action)

def _create_sorter(dir):
	def reset_pos(j):
		if dir == North:
			go_to(get_pos_x(), j)
		else:
			go_to(j, get_pos_y())
	def sort():
		for i in range(SIZE):
			is_sorted = True
			for j in range(SIZE - i - 1):
				reset_pos(j)
				if measure() > measure(dir):
					is_sorted = False
					swap(dir)
				move(dir)
			if is_sorted:
				return
	return sort

def _reset():
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Cactus)
	try_watering()

def _action():
	plant(Entities.Cactus)
	try_watering()

if __name__ == "__main__":
	# set_world_size(4)
	# SIZE = get_world_size()
	# _for_all_row(_reset)
	# row_sort = _create_sorter(East)
	# col_sort = _create_sorter(North)
	# home()
	# for_each_row_for = _create_for_each_for(North)
	# for_each_col_for = _create_for_each_for(East)
	# for_each_row_for(row_sort)
	# for_each_col_for(col_sort)
	# harvest()
	# _for_all_row(_action)
	get_cactus(1000000000)
	while True:
		pass
	# multi_cactus(1000000000)
	