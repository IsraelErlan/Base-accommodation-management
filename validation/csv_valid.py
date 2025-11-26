def is_valid_row(row):

    idf_id = row[0]
    first_digit = idf_id[0]
    if first_digit != '8':
        print("error in row: ", row)
        return False
    
    if not idf_id.isdigit():
        print("error in row: ", row)
        return False
    
    # distance = row[5]
    # print(distance)
    # if not distance.isdidit():
    #      print("error in row: ", row)
    #      return False
    
    return True

def is_valid_csv(rows):
    for row in rows:
            if not is_valid_row(row):
                return False
    
    return True
