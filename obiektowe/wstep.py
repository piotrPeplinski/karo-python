car1 = {
    'brand': 'Toyota',
    'model': 'Corolla',
    'mileage': 60000,

}

car2 = {
    'brand': 'Fiat',
    'model': 'Uno',
    'mileage': 80000,
}
#metoda = funkcja w klasie
#dunder metody
#dunder = double underscore / magic methods, wywoluja sie same w okreslonych sytuacjach
#self = instancja (obiekt)

#dunder metoda:
# - metoda instancji
# - posiada predefiniowana nazwe oraz argumenty
# - wywoluje sie ,,sama" - nie wywolujemy ich po nazwie, tylko wywoluje sie samoistnie podczas konkretnych operacji
# - narzuca co (typ) musi byc zwrocone

# kwota, waluta kwoty, na jaka walute

#metoda statyczna
# - nie korzysta z atrybutow/metod instancji ani klasy
# jest w klasie ze wzgledu na zwiazek logiczny, ale dzialaby tak samo poza klasa

class Car:
    
    cars = []

    def __init__(self, marka: str, wydanie: str, mileage: float | int) -> Car: #konstruktor
        """Represantation of a car
           
        Args:
            marka (str): brand of a car
            wydanie (str): model of a car
            mileage (float | int): how many miles the car has driven

        Returns:
            Car: car object
        """
        print('Uruchumiono __init__')
        self.brand = marka
        #self.nazwa_atrybutu = wartosc
        self.model = wydanie
        self.__mileage = mileage
        self.check_and_update_state()
        Car.cars.append(self)

    def drive(self, trip_distance: int|float)->None:
        """drive a car, update mileage

        Args:
            trip_distance (int | float): how long is the drive
        """
        self.__mileage += trip_distance
        self.check_and_update_state()

    def check_and_update_state(self):
        if self.__mileage > 5000:
            self.is_new = False
        else:
            self.is_new = True

    def __getitem__(self, key): #klucz to liczba/string
        """umozliwia nam indeksowanie obiektu

        Args:
            key (int | string): klucz do indeksowania

        Returns:
            Car: car object 
        """
        return Car.cars[key]

    def __len__(self): #musi zwracac int
        """Umozliwia sprawdzanie dlugosci obiketu - funckja len

        Returns:
            int: length
        """
        return len(Car.cars)

    def __str__(self):
        return f"""Brand: {self.brand}\nModel: {self.model}\nState: {'New' if self.is_new else 'Used'}\nMileage: {self.__mileage}"""

    @staticmethod
    def convert_speed(speed_in_kmh):
        return round(speed_in_kmh / 3.6, 0)

    @classmethod
    def create_from_string(cls, args:str):
        brand, model, mileage = args.split(',')
        return cls(brand,model,float(mileage))

    @classmethod
    def delete_old_cars(cls):
        for car in cls.cars:
            if car.__mileage > 50000:
                cls.cars.remove(car)

car3 = Car('Toyota', 'Corolla', 10000)
car4 = Car('Audi', 'A4', 3000)
car5 = Car('Audi', 'A6', 52000)
args = 'VW,Golf,4000'
car6 = Car.create_from_string(args)

class Truck(Car):
    pass

#klasa potomna (Truck) dziedziczy wszystkie metody i atrybuty

truck1 = Truck('Man','aveo', 30000)
print(truck1)
print(Truck.cars)
