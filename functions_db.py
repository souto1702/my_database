import logging 

logger = logging.getLogger(__name__)

def insert_db(database:list,value):
    if isinstance(value, list):
        database.extend(value)
    else:
        database.append(value)
    print(f"Value {value} inserted into database.")
    return database
    
def delete_db(database:list,value):
    if value in database:
        database.remove(value)
        print(f"Value {value} deleted from database.")
    else:
        print(f"Value {value} not found in database.")
    return database

def update_db(database:list,old_value,new_value):
    if old_value in database:
        index = database.index(old_value)
        database[index] = new_value
        print(f"Value {old_value} updated to {new_value} in database.")
    else:
        print(f"Value {old_value} not found in database.")
    return database

def value_exists(database:list,value):
    if value in database:
        logger.info("Value %s exists in database.", value)
        return True
    
    logger.info("Value %s does not exist in database.", value)
    return False



