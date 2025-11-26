class Soldier:

    def __init__(self, idf_id: str,
                  first_name: str, 
                  last_name: str,
                  gender: str,
                  sity: str,
                  distance: int,
                  placement_status:str = 'לא שובץ'):
        
        self.idf_id = idf_id
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.sity = sity
        self.distance = distance
        self.placement_status = placement_status
