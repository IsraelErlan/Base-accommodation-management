from fastapi import UploadFile
from config import app
from logic.csv_handle import convert_file_to_list, sort_by_distance, convert_rows_to_objs
from logic.placements import placements
from validation.csv_valid import is_valid_csv
from classes.soldier_class import Soldier
from logic.init_dorms import init_dorms





@app.post('/assignWithCsv')
def upload_csv(file: UploadFile):
    if file.content_type != 'text/csv':
        return {"Error": "File must be csv"}

    rows = convert_file_to_list(file)

    if not is_valid_csv(rows):
        return {"Error": "One or more of the values ​​entered are invalid."}
    
    sorted_soldiers = sort_by_distance(rows)
    
    objs_soldiers = convert_rows_to_objs(sorted_soldiers, Soldier)

    current_dorms = init_dorms()


    global soldiers_with_room
    global waiting_list
    soldiers_with_room, waiting_list = placements(current_dorms, objs_soldiers)

     
    response = {"soldiers with room": len(soldiers_with_room),
            "soldiers in waiting list": len(waiting_list),
            "all soldiers": soldiers_with_room + waiting_list}


    return response


@app.get('/waitingList')
def get_waiting_list():
    return {"waiting_list": waiting_list}

@app.get('/search/{id}')
def search_soldier_by_id(id: str):
    for soldier in waiting_list:
        if soldier.idf_id == id:
            return soldier
        
    for soldier in soldiers_with_room:
        if soldier.idf_id == id:
            return soldier
        
    return {"message": "soldier not fount"}






    
    