from __builtins__ import *
from utils import *

def turn_right(f):
	return (f + 1) % 4

def turn_left(f):
	return (f - 1) % 4

def mazeMulti(limit):
	clear()
	world_size = get_world_size()
	substance = world_size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)

	directions = [North, East, South, West]
	dx = [0, 1, 0, -1]
	dy = [1, 0, -1, 0]

	drones_x = 8
	drones_y = 4
	area_size_x = world_size // drones_x
	area_size_y = world_size // drones_y
	areas = []
	for i in range(drones_x):
		for j in range(drones_y):
			areas.append((i * area_size_x, j * area_size_y))
	quick_print(areas)

	def right_hand_solve(init_facing, main_drone=False):
		cx, cy = get_position()
		facing = init_facing

		while num_items(Items.Gold) < limit:
			treasure_pos = measure()
			if treasure_pos == None:
				if main_drone:
					return
				continue
			if cx == treasure_pos[0] and cy == treasure_pos[1]:
				quick_print("Found treasure at: ", cx, ", ", cy)
				harvest()
				return

			right = turn_right(facing)
			if can_move(directions[right]):
				facing = right
				move(directions[facing])
				cx += dx[facing]
				cy += dy[facing]
			elif can_move(directions[facing]):
				move(directions[facing])
				cx += dx[facing]
				cy += dy[facing]
			else:
				left = turn_left(facing)
				if can_move(directions[left]):
					facing = left
					move(directions[facing])
					cx += dx[facing]
					cy += dy[facing]
				else:
					facing = (facing + 2) % 4
					move(directions[facing])
					cx += dx[facing]
					cy += dy[facing]

	def left_hand_solve(init_facing):
		cx, cy = get_position()
		facing = init_facing

		while num_items(Items.Gold) < limit:
			treasure_pos = measure()
			if treasure_pos == None:
				continue
			if cx == treasure_pos[0] and cy == treasure_pos[1]:
				quick_print("Found treasure at: ", cx, ", ", cy)
				harvest()
				return
			
			left = turn_left(facing)
			if can_move(directions[left]):
				facing = left
				move(directions[facing])
				cx += dx[facing]
				cy += dy[facing]
			elif can_move(directions[facing]):
				move(directions[facing])
				cx += dx[facing]
				cy += dy[facing]
			else:
				right = turn_right(facing)
				if can_move(directions[right]):
					facing = right
					move(directions[facing])
					cx += dx[facing]
					cy += dy[facing]
				else:
					facing = (facing + 2) % 4
					move(directions[facing])
					cx += dx[facing]
					cy += dy[facing]

	count = 0
	while num_items(Items.Gold) < limit:
		start = get_time()
		startGold = num_items(Items.Gold)
		quick_print('start harvesting treasure (multi-drone)')
		
		if count == 0:
			# === 1. 分配並啟動 drone，各自移動到分配區域，準備就緒（僅第一輪） ===
			for i in range(len(areas) - 1):
				gx, gy = areas[i]
				def task():
					moveToPos(gx, gy, world_size, True)
					if is_even(i):
						right_hand_solve(i % 4)
					else:
						left_hand_solve(i % 4)
				spawn_drone(task)

			# === 2. 主線程移動到自己的起點，並種植 Bush（僅第一輪） ===
			sx0, sy0 = areas[-1]
			moveToPos(sx0, sy0, world_size, False)
		plant(Entities.Bush)
	
		# === 3. 所有 drone 就位後，使用 Weird_Substance 生成迷宮 ===
		use_item(Items.Weird_Substance, substance)

		# === 4. 主線程開始尋寶（主線程遇到 treasure_pos==None 直接結束） ===
		right_hand_solve(0, True)

		count += 1
		quick_print('round: ' + str(count))
		quick_print('total get: ' + str(num_items(Items.Gold) - startGold))
		quick_print('total time: ' + str(get_time() - start) + ' seconds')

def mazeMin(limit):
	clear()
	drones = max_drones()
	if drones <= 8:
		drones = 4
		world_size = 2
	elif drones <= 16:
		set_world_size(4)
		world_size = 4
	elif drones <= 32:
		set_world_size(5)
		drones = 25
		world_size = 5
	substance = world_size * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
	count = 0
	areas = []
	for i in range(world_size):
		for j in range(world_size):
			areas.append((i, j))

	for idx in range(drones):
		gx, gy = areas[idx]
		def task():
			moveToPos(gx, gy, world_size, False)
			while num_items(Items.Gold) < limit:
				cx, cy = get_position()
				treasure_pos = measure()
				if treasure_pos == None:
					continue
				if cx == treasure_pos[0] and cy == treasure_pos[1]:
					harvest()
		spawn_drone(task)
	
	cx, cy = areas[-1]
	moveToPos(cx, cy, world_size, False)
	while num_items(Items.Gold) < limit:
		start = get_time()
		startGold = num_items(Items.Gold)
		cx, cy = get_position()
		treasure_pos = measure()
		if treasure_pos == None:
			plant(Entities.Bush)
			use_item(Items.Weird_Substance, substance)
			count += 1
			# quick_print('round: ' + str(count))
			# quick_print('total get: ' + str(num_items(Items.Gold) - startGold))
			# quick_print('total time: ' + str(get_time() - start) + ' seconds')
		elif cx == treasure_pos[0] and cy == treasure_pos[1]:
			harvest()
			continue

if __name__ == "__main__":
	#mazeMulti(1000000000)
	mazeMin(100000000)