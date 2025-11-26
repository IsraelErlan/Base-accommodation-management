import csv
import io


def convert_file_to_list(file):
    content = file.file.read().decode("utf-8")
    reader = csv.reader(io.StringIO(content))
    header = next(reader)
    rows = list(reader)
    return rows


def sort_by_distance(rows):
    result = sorted(rows, key= lambda row: int(row[5]), reverse=True)
    return result



def convert_row_to_obj(row: list, cls):
    
    idf_if, first_name, last_name, gender, sity,distance = row
    obj = cls(idf_if, first_name, last_name, gender, sity, int(distance))
    return obj

def convert_rows_to_objs(rows, cls):
    result = []
    for row in rows:
        soldier = convert_row_to_obj(row, cls)
        result.append(soldier)
    return result







# a= convert_row_to_obj([
#         "8841961",
#         "אלון",
#         "בכר",
#         "זכר",
#         "אילת",
#         "1"
#     ], Soldier)

# print(a.first_name, a.gender, type(a.distance))

# test = []
# for i in range(10):
#     test.append(['a', 'q', 'i', 99, '7', i, 'y'])

# print(sort_by_distance(test))


