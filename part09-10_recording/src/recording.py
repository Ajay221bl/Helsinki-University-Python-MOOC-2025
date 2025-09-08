# WRITE YOUR SOLUTION HERE:
class Recording:
    def __init__(self, length: int):
        if length >= 0:
            self.__length = length
        else:
            raise ValueError()

    @property
    def length(self):
        return self.__length
    
    @length.setter
    def length(self, l):
        if l >=0:
            self.__length = l
        else:
            raise ValueError()
        

if __name__ == "__main__":
    the_wall = Recording(-1)
    print(the_wall.length)
    the_wall.length = 44
    print(the_wall.length)