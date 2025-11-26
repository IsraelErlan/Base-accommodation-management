

def placements(current_dorms, soldiers):
    waiting_list = soldiers
    soldiers_with_room = []


    for dorm in current_dorms:
        for room in dorm.rooms:
            for bed in range(room.beds):

                if len(waiting_list) > 0:
                    soldier = waiting_list[0]
                    soldier.placement_status = 'שובץ'
                    soldier.dorm = dorm.name
                    soldier.room = room.id
                    soldiers_with_room.append(soldier)
                    
                    waiting_list.pop(0)

    for soldier in waiting_list:
        soldier = {"soldier": soldier,
                   "message": "The soldier is on the waiting list."}
        

    return {"soldiers with room": len(soldiers_with_room),
            "soldiers in waiting list": len(waiting_list),
            "all soldiers": soldiers_with_room + waiting_list}

                

