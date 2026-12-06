class Car:
    def __init__(self, brand, model, horsepower):
        self.brand = brand
        self.model = model
        self.horsepower = horsepower
        self.is_running = False

    def start_engine(self):
        if not self.is_running:
            self.is_running = True
            print(f"{self.brand} {self.model} ({self.horsepower} л.с.): двигатель запущен.")
        else:
            print(f"{self.brand} {self.model}: двигатель уже работает.")

    @staticmethod
    def create_from_catalog(catalog_code):
        if catalog_code == "camry_comfort":
            return Car("Toyota", "Camry", 181)
        elif catalog_code == "octavia_style":
            return Car("Skoda", "Octavia", 150)
        else:
            return Car("Lada", "Vesta", 106)


my_car = Car.create_from_catalog("camry_comfort")

my_car.start_engine()