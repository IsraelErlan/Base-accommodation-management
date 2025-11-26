from classes.room_class import Room

class BaseDorm:
    def __init__(self, id: int, name: str, num_of_rooms: int):
        self.id = id
        self.name = name
        self.rooms = [None] * num_of_rooms
        self.available_rooms = num_of_rooms

    def init_rooms(self, num_of_beds):
        for index in range(len(self.rooms)):
            room_id = index + 1
            room = Room(room_id, num_of_beds)
            self.rooms[index] = room

    def get_available_rooms(self):
        return self.available_rooms
    
    def has_available_rooms(self):
        if self.get_available_rooms() > 0:
            return True
        return False


    
    