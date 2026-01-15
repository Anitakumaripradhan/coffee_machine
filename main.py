from menu import Menu
from coffeemaker import CoffeeMaker
from moneymachine import MoneyCounter

money_machine = MoneyCounter()
Coffee_maker = CoffeeMaker()
menu = Menu()

is_on = True

while is_on:
    options = menu.get_items()
    choice = input("what do you want to purchase?\n")
    
    if choice == "off":
        is_on = False
        print("Machine is off\n")
    elif choice == "report":
        Coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        
        if drink and money_machine.upi_payment(choice):
            Coffee_maker.make_coffee(drink)
                
            
        
    