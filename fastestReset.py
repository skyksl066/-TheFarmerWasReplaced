from __builtins__ import *
from basics import get_grass, get_wood, get_carrot, get_bush, get_pumpkin, get_cactus, get_gold, get_bone, get_power
from multi import multi_grass, multi_wood, multi_carrot, multi_gold, multi_cactus, multi_pumpkin, multi_sunflowers

ITEM2SEED = {
	Items.Hay: Entities.Grass,
	Items.Wood: Entities.Tree,
	Items.Carrot: Entities.Carrot,
	Items.Pumpkin: Entities.Pumpkin,
	Items.Cactus: Entities.Cactus,
	Items.Bone: Entities.Apple,
}

CARROTS = 0

def log_inventory():
	data = ''
	for item in list(Items):
		n = num_items(item)
		if n > 0:
			name = str(item)[6::]
			data += name + ':' + str(n) + ' '
	quick_print('【解鎖後庫存】' + data)

def check_and_get_resource(item, requested):
	have = num_items(item)
	need = max(0, requested - have)
	if need == 0:
		return

	if item in ITEM2SEED:
		entity = ITEM2SEED[item]
		costs = get_cost(entity)
		tiles = SIZE * SIZE
		if item == Items.Pumpkin:
			per_round = SIZE ** 3
			rounds = -(-need // per_round)
			for sub_item in costs:
				if sub_item == item:
					continue
				# 失敗補正 * 1.2
				sub_need = costs[sub_item] * tiles * rounds * 1.2
				check_and_get_resource(sub_item, sub_need)
		elif item == Items.Cactus or item == Items.Bone:
			per_round = tiles ** 2
			rounds = -(-need // per_round)
			for sub_item in costs:
				if sub_item == item:
					continue
				# 仙人掌種植不會失敗，tiles**2 放大，係數 1.0
				sub_need = costs[sub_item] * tiles * rounds * 0.8
				check_and_get_resource(sub_item, sub_need)
		else:
			for sub_item in costs:
				if sub_item == item:
					continue
				# 備料量取「目標數量」和「農場格數」的較大值
				sub_need = costs[sub_item] * need
				check_and_get_resource(sub_item, sub_need)

	get_items(item, need)

def get_items(item, amount):
	target = num_items(item) + amount

	if num_unlocked(Unlocks.Sunflowers) >= 1 and CARROTS > 0:
		if num_items(Items.Power) < 10000:
			if max_drones() > 1:
				plant_count = min(amount * 0.1, CARROTS)
				multi_sunflowers(plant_count)
			# else:
				# get_power(CARROTS)

	if item == Items.Wood:
		if max_drones() > 1:
			multi_wood(target, True)
		else:
			if num_unlocked(Unlocks.Trees) >= 1:
				get_wood(target, True)
			else:
				get_bush(target)
	elif item == Items.Carrot:
		if max_drones() > 1:
			multi_carrot(target)
		else:
			get_carrot(target)
	elif item == Items.Hay:
		if max_drones() > 1:
			multi_grass(target)
		else:
			get_grass(target)
	elif item == Items.Pumpkin:
		if max_drones() > 1:
			multi_pumpkin(target)
		else:
			get_pumpkin(target)
	elif item == Items.Cactus:
		if max_drones() > 1:
			multi_cactus(target)
		else:
			get_cactus(target)
	elif item == Items.Gold:
		if max_drones() >= 16:
			multi_gold(target)
		else:
			get_gold(target)
	elif item == Items.Bone:
		get_bone(target)
		
def main():
	global SIZE
	global CARROTS
	want_unlock = [
		# 100到500
		Unlocks.Speed,
		Unlocks.Grass, # 2 300
		Unlocks.Expand, # 1 30
		Unlocks.Plant,
		Unlocks.Carrots,
		Unlocks.Trees, # 1 50
		Unlocks.Watering, # 1 50
		Unlocks.Speed,
		Unlocks.Expand, # 2 20
		Unlocks.Speed,
		Unlocks.Expand, # 3 50
		Unlocks.Speed,
		Unlocks.Expand, # 4 150
		Unlocks.Grass, # 3 500
		Unlocks.Carrots,
		Unlocks.Trees, # 2 300
		Unlocks.Watering, # 2 200

		# 500以上
		Unlocks.Fertilizer,
		Unlocks.Sunflowers,
		Unlocks.Pumpkins, # 1 500
		Unlocks.Cactus,
		Unlocks.Grass, # 4 2500
		Unlocks.Grass, # 5 12500
		Unlocks.Trees, # 3 1200
		Unlocks.Trees, # 4 4800
		Unlocks.Fertilizer,
		Unlocks.Fertilizer,
		Unlocks.Watering, # 3 800
		Unlocks.Speed,
		Unlocks.Pumpkins, # 2 1000
		Unlocks.Pumpkins, # 3 4000
		Unlocks.Carrots, # 1 50
		Unlocks.Carrots, # 2 250
		Unlocks.Carrots, # 3 1250
		Unlocks.Carrots, # 4 6250
		Unlocks.Expand, # 5 1000
		
		# 10,000以上
		Unlocks.Watering, # 4
		Unlocks.Grass, # 6 62500
		Unlocks.Trees, # 5 19200
		Unlocks.Fertilizer,
		Unlocks.Mazes, # 1 1000
		Unlocks.Megafarm, # 1
		Unlocks.Grass, # 7 312000
		Unlocks.Trees, # 6 76800
		Unlocks.Watering,# 5
		Unlocks.Megafarm, # 2
		Unlocks.Watering, # 6
		Unlocks.Mazes, # 2 12000
		Unlocks.Mazes, # 3 72000
		Unlocks.Carrots, # 5 31200
		# Unlocks.Pumpkins, # 5 64000
		# Unlocks.Expand, # 7 64000

		# 100,000以上
		# Unlocks.Grass, # 7 
		# Unlocks.Grass, # 8
		# Unlocks.Grass, # 9
		Unlocks.Trees, # 7 307000
		Unlocks.Trees, # 8
		# Unlocks.Trees, # 9
		# Unlocks.Trees, # 10
		Unlocks.Megafarm, # 3
		Unlocks.Watering, # 7
		Unlocks.Watering, # 8
		# Unlocks.Megafarm, # 5
		# Unlocks.Watering, # 9
		Unlocks.Carrots, # 6 156000
		# Unlocks.Pumpkins, # 6 256000
		# Unlocks.Pumpkins, # 7 1020000
		# Unlocks.Expand, # 8 512000
		Unlocks.Cactus,
		Unlocks.Pumpkins, # 4 16000
		Unlocks.Expand, # 6 8000
		Unlocks.Mazes, # 4 432000
		Unlocks.Megafarm, # 4
		# Unlocks.Cactus,
		# Unlocks.Cactus,

		# 前置條件
		Unlocks.Dinosaurs, # 1 2000
		Unlocks.Dinosaurs, # 2 12000
		Unlocks.Dinosaurs, # 3 72000
		Unlocks.Dinosaurs, # 4 432000

		# 1,000,000以上
		Unlocks.Leaderboard
	]
	# myUnlocks = list(Unlocks)

	start_time = get_time()
	while len(want_unlock) > 0:
		SIZE = get_world_size()
		unlock_name = str(want_unlock[0])
		unlock_level = str(num_unlocked(want_unlock[0]) + 1)
		quick_print('【開始解鎖】' + unlock_name + ' 等級 ' + unlock_level)
		costs = get_cost(want_unlock[0])
		
		if unlock(want_unlock[0]) or len(costs) == 0:
			quick_print('【完成解鎖】' + unlock_name + ' 等級 ' + unlock_level + '，耗時 ' + str(get_time() - start_time) + ' 秒')
			log_inventory()
			CARROTS = num_items(Items.Carrot)
			want_unlock.pop(0)
			start_time = get_time()
			continue
		
		quick_print('【需求資源】')
		for item in costs:
			quick_print('  ' + str(item) + ': ' + str(costs[item]))
			check_and_get_resource(item, costs[item])

if __name__ == "__main__":
	main()