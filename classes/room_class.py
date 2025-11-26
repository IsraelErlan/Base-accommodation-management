class Room: 

    def __init__(self, id: int, beds: int):
        self.id = id
        self.beds =  beds
        self.available_beds = beds

    def get_available_beds(self):
        return self.available_beds
    
    def add_soldier_to_room(self):
        if self.get_available_beds > 0:
            self.available_beds -= 1

    def has_available_beds(self):
        if self.get_available_beds > 0:
            return True
        return False

    
        