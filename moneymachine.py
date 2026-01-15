import qrcode
import os
from urllib.parse import quote
from menu import Menu
class MoneyCounter:
    currency = "rupees"
    
    def __init__(self):
        self.money_received = 0
        self.tip = 0
        
    def report(self):
        print(f"Money received = {self.money_received},tip received = {self.tip}")
        
    def upi_payment(self, order):
        menu = Menu()
        self.order = menu.find_drink(order)
        cost = self.order.cost
        coffee = self.order.name
        name = "Anita Kumari Pradhan"
        note = f"For buying {coffee}"
        upi_url = (
            f"upi://pay?"
            f"pa=7978933279@ibl&"
            f"pn={quote(name)}&"
            f"tn={quote(note)}&"
            f"am={cost}&"
            f"cu=INR"
        )
        qr = qrcode.make(upi_url)
        qr.save("Myqr.jpg")
        self.money_received += cost
        os.startfile("Myqr.jpg")
        return True

if __name__ == "__main__":       
    qr = MoneyCounter()
    qr.upi_payment("latte")