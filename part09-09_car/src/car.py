# WRITE YOUR SOLUTION HERE:
class Car:
    def __init__(self):
        self.__amount_of_petrol = 0
        self.__odo_reading = 0

    def fill_up(self):
        if self.__amount_of_petrol == 0:
            self.__amount_of_petrol += 60
    
    def drive(self, km: int):
        if self.__amount_of_petrol >= km:
            self.__odo_reading += km
            self.__amount_of_petrol -= km
        elif self.__amount_of_petrol < km:
            self.__odo_reading += self.__amount_of_petrol
            self.__amount_of_petrol = 0
    def __str__(self):
        return f"Car: odometer reading {self.__odo_reading} km, petrol remaining {self.__amount_of_petrol} litres "


if __name__ == "__main__":
    car = Car()
    print(car)
    car.fill_up()
    print(car)
    car.drive(20)
    print(car)
    car.drive(50)
    print(car)
    car.drive(10)
    print(car)
    car.fill_up()
    car.fill_up()
    print(car)