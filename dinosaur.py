from __builtins__ import *
from utils import try_power, home

def _build_hamiltonian(grid_w, grid_h):
	path = [(0, 0)]
	for y in range(grid_h):
		if y % 2 == 0:
			for x in range(1, grid_w):
				path.append((x, y))
		else:
			for x in range(grid_w - 1, 0, -1):
				path.append((x, y))
	for y in range(grid_h - 1, 0, -1):
		path.append((0, y))
	return path

def _move(direction, snake_body):
	hx, hy = snake_body[0]
	if direction == North: 
		nx, ny = hx, hy + 1
	elif direction == South: 
		nx, ny = hx, hy - 1
	elif direction == East:  
		nx, ny = hx + 1, hy
	elif direction == West:  
		nx, ny = hx - 1, hy
	else: 
		return False, snake_body

	result = move(direction)
	if result:
		snake_body = [(nx, ny)] + snake_body[:-1]
	return result, snake_body

def _to_dir(cur, nxt):
	dx = nxt[0] - cur[0]
	dy = nxt[1] - cur[1]
	if dy > 0: 
		return North
	elif dy < 0: 
		return South
	elif dx > 0: 
		return East
	else:        
		return West

def _snakeMoveToPos(tx, ty, snake_body, HAM_PATH, HAM_INDEX):
	goal = (tx, ty)
	n = len(HAM_PATH)
	while True:
		pos = snake_body[0]
		if pos == goal:
			return snake_body
		cur_idx  = HAM_INDEX[pos]
		next_pos = HAM_PATH[(cur_idx + 1) % n]
		direction = _to_dir(pos, next_pos)
		result, snake_body = _move(direction, snake_body)
		if not result:
			break
	return snake_body

def dinosaur(limit):
	world_size = get_world_size()
	HAM_PATH = _build_hamiltonian(world_size, world_size)
	HAM_INDEX = {}
	_i = 0
	for _p in HAM_PATH:
		HAM_INDEX[_p] = _i
		_i += 1
	while num_items(Items.Bone) < limit:
		try_power(10)
		home()
		snake_body = [(0, 0)]
		# start = get_time()
		# startBone = num_items(Items.Bone)
		# quick_print('start harvesting bone')
		change_hat(Hats.Dinosaur_Hat)
		while True:
			m = measure()
			if m != None:
				next_x, next_y = m
				snake_body = _snakeMoveToPos(next_x, next_y, snake_body, HAM_PATH, HAM_INDEX)
			else:
				change_hat(Hats.Dinosaur_Hat)
				break
				
		# quick_print('total get: ' + str(num_items(Items.Bone) - startBone))
		# quick_print('total time: ' + str(get_time() - start) + ' seconds')

if __name__ == "__main__":
	set_world_size(6)
	dinosaur(40000000)
		