class building:
    def __init__(self, area, price, inhabitants):
        self.area = area
        self.price = price
        self.inhabitants = inhabitants

    def cost(self):
        return self.area*self.price

    def cost_per_inn(self):
        return self.cost()/self.inhabitants
    
    def __lt__(self, other):
        if isinstance(other, building):
            return self.cost()<other.cost()
        else:
            print('Не сравнивается, разные типы данных')

class countryhouse(building):
    def __init__(self, area, price, inhabitants, garden): #добавила площадь сада, ее надо в методах добавить к площади дома
        self.area = area
        self.price = price
        self.inhabitants = inhabitants
        self.garden=garden

    def cost(self):
        return (self.garden+self.area)*self.price #второй метод считается по той же формуле

class flat(building):
    def __init__(self, area, price, inhabitants, illegals): #добавила количество нелегально зарегистрированных жителей, их надо прибавить к количеству реальных жильцов для расчета второго метода
        self.area = area
        self.price = price
        self.inhabitants = inhabitants
        self.illegals=illegals

    def cost_per_inn(self):
        return self.cost()/(self.inhabitants+self.illegals)
    #первый метод остается тем же 

#проверяем
country = countryhouse(120, 100, 3, 40)
kv110 = flat(90, 200, 4, 1)

print(country)
print(flat)
print(country.cost())
print(country.cost_per_inn())
print(kv110.cost())
print(kv110.cost_per_inn())
print(kv110<country)
print(kv110<42)

    



