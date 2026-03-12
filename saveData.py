import pickle

dataFile = "userFile.pkl"


def save(userObject):
    with open(dataFile, 'ab') as file:
        pickle.dump(userObject, file)
        
        
def load():
    try:
        with open(dataFile, 'rb') as file:
            return pickle.load(file)
    except(FileNotFoundError):
        return -1
        

