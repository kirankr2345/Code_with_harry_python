class Dog:

    def bark(self):
        print('boww boww')

    def tail(self):
        print('very cute')

class Animal:

    def bark(self):
        print('ambbbhhhh')

    def tail(self):
        print('lok like normal')


def main(sound):
    sound.bark()
    sound.tail()



ani = Dog()
main(ani)


# class Duck:
#     def fly(self):
#         return "Flap flap!"
        
#     def quack(self):
#         return "Quack!"

# class Airplane:
#     def fly(self):
#         return "Engines roaring!"
        
#     def quack(self):
#         return "I am a metal bird!"

# # A function that expects ANY object with a fly() and quack() method
# def lift_off(flyable_thing):
#     print(flyable_thing.fly())
#     print(flyable_thing.quack())

# # Executing the function with different object types
# bird = Duck()
# jet = Airplane()

# lift_off(bird)  # Works perfectly
# # lift_off(jet)   # Also works perfectly, despite being a completely different class


class Bird:
    def fly(self):
        print("fly with wings")

class Airplane:
    def fly(self):
        print("fly with fuel")

class Fish:
    def swim(self):
        print("fish swim in sea")