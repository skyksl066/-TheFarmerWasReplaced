from __builtins__ import *
from utils import *
from mazeSingle import a_maze_ing
from dinosaur import dinosaur
from cactus import get_cactus
from pumpkin import get_pumpkin

def get_grass(limit):
	if num_items(Items.Hay) >= limit:
		return
	clear()
	set_world_size(0)
	quick_print('get_grass: ' + str(limit))
	try_power()

	while num_items(Items.Hay) < limit:
		if can_harvest():
			harvest()
		move_next()
		try_power(30)

def get_bush(limit):
	if num_items(Items.Wood) >= limit:
		return
	set_world_size(0)
	quick_print('get_bush: ' + str(limit))
	try_power()
	moveToPos(0, 0, get_world_size(), True)

	while num_items(Items.Wood) < limit:
		if can_harvest():
			harvest()
		plant(Entities.Bush)
		try_watering()
		move_next()
		try_power(30)

def get_carrot(limit):
	if num_items(Items.Carrot) >= limit:
		return
	set_world_size(0)
	quick_print('get_carrot: ' + str(limit))
	try_power()

	while num_items(Items.Carrot) < limit:
		if can_harvest():
			harvest()
		if get_ground_type() != Grounds.Soil:
			till()
		if not has_resources(Entities.Carrot):
			break
		plant(Entities.Carrot)
		try_watering()
		move_next()
		try_power(30)

def get_wood(limit, fertilize=False):
	if num_items(Items.Wood) >= limit:
		return
	set_world_size(0)
	world_size = get_world_size()
	quick_print('get_wood: ' + str(limit))
	try_power()
	moveToPos(0, 0, world_size, True)

	while num_items(Items.Wood) < limit:
		if can_harvest():
			harvest()
		p = get_pos_x() + get_pos_y()
		if p % 2 == 0:
			plant(Entities.Tree)
			try_watering()
			if fertilize:
				try_fertilize()
		else:
			plant(Entities.Bush)
		move_next()
		try_power(30)

	# 收完再出圈
	for i in range(world_size):
		for j in range(world_size):
			moveToPos(i, j, world_size, True)
			harvest()

def get_gold(limit):
	if num_items(Items.Gold) >= limit:
		return
	set_world_size(8)
	quick_print('get_gold: ' + str(limit))
	a_maze_ing(limit)

def get_bone(limit):
	if num_items(Items.Bone) >= limit:
		return
	quick_print('get_bone: ' + str(limit))
	set_world_size(10)
	dinosaur(limit)
	clear()

def get_power(limit):
	if num_items(Items.Power) >= limit:
		return
	quick_print('get_power: ' + str(limit))
	set_world_size(0)
	world_size = get_world_size()

	while num_items(Items.Power) < limit:
		moveToPos(0, 0, world_size, True)

		# 先種植並測量所有格子
		grid = []
		for i in range(world_size):
			row = []
			for j in range(world_size):
				moveToPos(i, j, world_size, True)
				if get_ground_type() != Grounds.Soil:
					till()
				if can_harvest():
					harvest()
				if not has_resources(Entities.Sunflower):
					break
				plant(Entities.Sunflower)
				try_watering()
				row.append(measure())
			grid.append(row)

		# 收集所有數值和座標
		val_pos_list = []
		for i in range(len(grid)):
			row = grid[i]
			for j in range(len(row)):
				val = row[j]
				val_pos_list.append((val, i, j))

		# 計數排序，val範圍7~15
		val_min = 7
		val_max = 15
		buckets = []
		for _ in range(val_max - val_min + 1):
			buckets.append([])

		for val, i, j in val_pos_list:
			bucket_idx = val - val_min
			buckets[bucket_idx].append((val, i, j))
			
		sorted_val_pos_list = []
		for idx in range(len(buckets)-1, -1, -1):
			for k in range(len(buckets[idx])):
				sorted_val_pos_list.append(buckets[idx][k])
		val_pos_list = sorted_val_pos_list

		# 依序收割
		for val, i, j in val_pos_list:
			moveToPos(i, j, world_size, True)
			while not can_harvest():
				do_a_flip()
			harvest()
		
		if not has_resources(Entities.Sunflower):
			break

if __name__ == "__main__":
	set_world_size(4)
	#get_cactus(10000000)
	#get_grass(1000000000)
	#get_wood(750000000)
	# get_carrot(1500000000)
	# get_pumpkin(802678750)
	get_power(100000000)
	