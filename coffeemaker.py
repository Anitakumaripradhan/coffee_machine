from menu import Menu
class CoffeeMaker:

    def __init__(self):
        self.resouces = {
            "coffee":100,
            "water": 0,
            "milk": 200
        }
        
    def report(self):
        print(f"coffee:{self.resouces["coffee"]}g")
        print(f"water:{self.resouces["water"]}ml")
        print(f"milk:{self.resouces["milk"]}ml")
        
    def is_resource_sufficient(self, order):
        self.can_make = True
        for items in order.ingredient:
            if order.ingredient[items] > self.resouces[items]:
                self.can_make = False
        return self.can_make
    
    def make_coffee(self, order):
        if self.is_resource_sufficient(order) == True:
            for items in order.ingredient:
                self.resouces[items] -= order.ingredient[items]
            print(f"Here is your {order.name}")
        else:
            print(f"We don't have sufficient ingredients to make {order.name}.")
            print(f"{order.cost} refunded to source account.")
                
                
if __name__ == "__main__":                
    coffee_maker = CoffeeMaker()
    coffee_maker.report()
    # print(coffee_maker.is_resource_sufficient(Menu().find_drink("latte")))
    coffee_maker.make_coffee(Menu().find_drink("latte"))
    coffee_maker.report()