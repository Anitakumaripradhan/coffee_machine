class MenuItem:
    def __init__(self, name, milk, water, coffee, cost):
        self.name = name
        self.ingredient = {
            "milk": milk,
            "water": water,
            "coffee": coffee}
        self.cost = cost
        
class Menu:
    item = MenuItem
    def __init__(self):
        self.latte = self.item(name="latte", water=200, milk=150, coffee=24, cost=250)
        self.espresso = self.item(name="espresso", water=50, milk=0, coffee=18, cost=150)
        self.cappuccino = self.item(name="cappuccino", water=250, milk=50, coffee=24, cost=300)
        self.menu = [
            self.latte,
            self.espresso,
            self.cappuccino
        ]
        
    def get_items(self):
        for items in self.menu:
            print(f"{items.name}:{items.cost} ruppess")
            
    def find_drink(self, order):
        for items in self.menu:
            if items.name == order:
                return items
        print("sorry! That item is not available.")
                
        
if __name__ == "__main__":          
    menu = Menu()
    # menu.get_items()
    print(menu.find_drink("latte"))
