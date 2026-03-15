from utils import *
from mazeMulti import mazeMin
from cactus import multi_cactus
from pumpkin import multi_pumpkin
from sunflowers import multi_sunflowers

def multi_grass(limit):
	if num_items(Items.Hay) >= limit:
		return
	clear()
	set_world_size(0)
	quick_print('multi_grass: ' + str(limit))
	world_size = get_world_size()
	while num_items(Items.Hay) < limit:
		for i in range(world_size):
			def task(ii=i):
				for j in range(world_size):
					moveToPos(ii, j, world_size, True)
					harvest()
			if not spawn_drone(task):
				task()

def multi_wood(limit, fertilize=False):
	if num_items(Items.Wood) >= limit:
		return
	set_world_size(0)
	quick_print('multi_wood: ' + str(limit))
	world_size = get_world_size()
	while num_items(Items.Wood) < limit:
		for i in range(world_size):
			def task(ii=i):
				for j in range(world_size):
					moveToPos(ii, j, world_size, True)
					if can_harvest():
						harvest()
					try_watering()
					if is_even(ii):
						if is_even(j):
							plant(Entities.Bush)
						else:
							plant(Entities.Tree)
							if fertilize:
								try_fertilize()
					else:
						if not is_even(j):
							plant(Entities.Bush)
						else:
							plant(Entities.Tree)
							if fertilize:
								try_fertilize()
			if not spawn_drone(task):
				task()

def multi_carrot(limit):
	if num_items(Items.Carrot) >= limit:
		return
	set_world_size(0)
	quick_print('multi_carrot: ' + str(limit))
	world_size = get_world_size()
	while num_items(Items.Carrot) < limit:
		for i in range(world_size):
			def task(ii=i):
				for j in range(world_size):
					moveToPos(ii, j, world_size, True)
					if get_ground_type() != Grounds.Soil:
						till()
					if can_harvest():
						harvest()
					try_watering()
					plant(Entities.Carrot)
			if not spawn_drone(task):
				task()

def multi_gold(limit):
	if num_items(Items.Gold) >= limit:
		return
	quick_print('multi_gold: ' + str(limit))
	mazeMin(limit)

if __name__ == "__main__":
	# for_all_row(harvest)
	#clear()
	# multi_grass(5000000)
	# multi_wood(4000000000)
	set_world_size(8)
	# multi_carrot(4200000000000)
	multi_pumpkin(500000000)
	