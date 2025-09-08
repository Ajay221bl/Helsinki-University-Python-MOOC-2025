# TEE RATKAISUSI TÄHÄN:

class Money:
    def __init__(self, euros: int, cents: int):
        self.__euros = euros
        self.__cents = cents

    def __str__(self):
        return f"{self.__euros}.{self.__cents:02} eur"

    def __eq__(self, another):
        if self.__euros + self.__cents * 0.01 == another.__euros + another.__cents * 0.01:
            return True
        else:
            return False
    
    def __gt__(self, another):
        if self.__euros + self.__cents * 0.01 > another.__euros + another.__cents * 0.01:
            return True
        else:
            return False
        
    def __lt__(self, another):
        first_num = self.__euros + self.__cents * 0.01
        second_num = another.__euros + another.__cents * 0.01
        result  = first_num + second_num
        if first_num < second_num:
            return True
        else:
            return False
    
    def __add__(self, another):
        result = self.__euros + self.__cents * 0.01 + another.__euros + another.__cents * 0.01
        return f"{result:.02f} eur"
    


    def __sub__(self, another):
        first_num = self.__euros + self.__cents * 0.01
        #print(first_num)
        second_num = another.__euros + another.__cents * 0.01
        #print(second_num)
        if first_num >= second_num:
            result = first_num - second_num
            return f"{result:.02f} eur"
        else:
            raise ValueError(f"a negative result is not allowed")
if __name__ == "__main__":
    e1 = Money(4, 1)
    e2 = Money(2, 95)

    e3 = e1 + e2
    e4 = e1 - e2

    print(e1)
    #print(e4)

    #e5 = e2 - e1
  

