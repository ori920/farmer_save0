   
# while True:
#     for j in range(get_world_size()):
#         harvest()
#         if get_water() < 0.6:
#             use_item(Items.Water)
#         # plant(Entities.Bush)# 灌木
#         # plant(Entities.Carrot)# 胡萝卜
#         plant(Entities.Pumpkin)# 南瓜
#         move(North)
#     move(East)

# 树*作物
# while True:
#     for x in range(get_world_size()):
#         for y in range(get_world_size()):
#             if can_harvest():
#                 harvest()
#             if get_water() < 0.5:
#                 use_item(Items.Water)
#             if (x + y) % 2 == 0:
#                 plant(Entities.Tree)
#             else:
#                 plant(Entities.Pumpkin)# 南瓜
#                 # plant(Entities.Carrot)# 胡萝卜
#             move(North)
#         move(East)
    
# 每次运行先回到起点 (0,0)
for i in range(get_pos_x()):
    move(West)
for i in range(get_pos_y()):
    move(South)

size = get_world_size()
sunflower_tiles = 3 * 4

# 初始扫描：把 12 朵向日葵的瓣数存进列表，索引 = x * 4 + y
petals = []
for x in range(size):
    for y in range(size):
        if x < 3 and y < 4:
            petals.append(measure())
        move(North)
    move(East)

while True:
    need_carrot = (size * size - sunflower_tiles) * get_cost(Entities.Pumpkin)[Items.Carrot]

    # 每轮从列表里找出当前最大瓣数
    max_petals = 0
    for i in range(len(petals)):
        if petals[i] != None:
            if petals[i] > max_petals:
                max_petals = petals[i]

    for x in range(size):
        for y in range(size):
            if x < 3 and y < 4:
                if can_harvest():
                    if measure() == max_petals:
                        harvest()
                        plant(Entities.Sunflower)
                        petals[x * 4 + y] = measure()
            else:
                if can_harvest():
                    harvest()
                if num_items(Items.Carrot) < need_carrot:
                    plant(Entities.Carrot)
                else:
                    plant(Entities.Pumpkin)
            move(North)
        move(East)

# for i in range(get_world_size()):
#     for j in range(get_world_size()):
#         harvest()
#         move(North)
#     move(East)
# clear()
# for i in range(get_world_size()):
#     for j in range(get_world_size()):
#         harvest()
#         till()# 耕地
#         move(North)
#     move(East)

