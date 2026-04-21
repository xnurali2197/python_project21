class Aggregation:
    def __init__(self, name):
        self.name = name
        self.values = []

    def add_value(self, value):
        self.values.append(value)

    def calculate_sum(self):
        return sum(self.values)

    def calculate_average(self):
        return sum(self.values) / len(self.values)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.aggregations = []

    def add_aggregation(self, aggregation):
        self.aggregations.append(aggregation)


class City:
    def __init__(self, name):
        self.name = name
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def calculate_total_sum(self):
        total_sum = 0
        for person in self.people:
            for aggregation in person.aggregations:
                total_sum += aggregation.calculate_sum()
        return total_sum

    def calculate_total_average(self):
        total_sum = 0
        total_count = 0
        for person in self.people:
            for aggregation in person.aggregations:
                total_sum += aggregation.calculate_sum()
                total_count += len(aggregation.values)
        return total_sum / total_count


city = City("Tashkent")
person1 = Person("John", 25)
person2 = Person("Alice", 30)

aggregation1 = Aggregation("aggregation1")
aggregation1.add_value(10)
aggregation1.add_value(20)

aggregation2 = Aggregation("aggregation2")
aggregation2.add_value(30)
aggregation2.add_value(40)

person1.add_aggregation(aggregation1)
person1.add_aggregation(aggregation2)

aggregation3 = Aggregation("aggregation3")
aggregation3.add_value(50)
aggregation3.add_value(60)

person2.add_aggregation(aggregation3)

city.add_person(person1)
city.add_person(person2)

print(city.calculate_total_sum())
print(city.calculate_total_average())
print(aggregation1.calculate_sum())
print(aggregation1.calculate_average())
print(aggregation2.calculate_sum())
print(aggregation2.calculate_average())
print(aggregation3.calculate_sum())
print(aggregation3.calculate_average())