from classes.base_dorm_class import BaseDorm

class Dorm_A(BaseDorm):
    def __init__(self, id = 1, name = 'dorm_a', num_of_rooms = 10):
        super().__init__(id, name, num_of_rooms)
        super().init_rooms(8)



class Dorm_B(BaseDorm):
    def __init__(self, id = 2, name = 'dorm_b', num_of_rooms = 10):
        super().__init__(id, name, num_of_rooms)
        super().init_rooms(8)
