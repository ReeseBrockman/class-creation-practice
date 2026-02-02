#menus

brunch = {
  'pancakes': 7.50, 'waffles': 9.00, 'burger': 11.00, 'home fries': 4.50, 'coffee': 1.50, 'espresso': 3.00, 'tea': 1.00, 'mimosa': 10.50, 'orange juice': 3.50
}

early_bird = {
  'salumeria plate': 8.00, 'salad and breadsticks (serves 2, no refills)': 14.00, 'pizza with quattro formaggi': 9.00, 'duck ragu': 17.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 1.50, 'espresso': 3.00,
}

dinner = {
  'crostini with eggplant caponata': 13.00, 'caesar salad': 16.00, 'pizza with quattro formaggi': 11.00, 'duck ragu': 19.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 2.00, 'espresso': 3.00,
}

kids = {
  'chicken nuggets': 6.50, 'fusilli with wild mushrooms': 12.00, 'apple juice': 3.00
}

arepa = {
  'arepa pabellon': 7.00, 'pernil arepa': 8.50, 'guayanes arepa': 8.00, 'jamon arepa': 7.50
}


#menu class declarations
class Menu:

  def __init__(self, name, items, start_time, end_time):
    self.name = name
    self.items = items
    self.start_time = start_time
    self.end_time = end_time

  def __repr__(self):
    def to_12hr(time):
      if time == 0:
        return "12am"
      elif time < 12:
        return f"{time}am"
      elif time > 12:
        return f"{time}pm"
      else:
        return f"{time-12}pm"
    return "{name} available from {start} to {end}".format(name=self.name, start=to_12hr(self.start_time), end=to_12hr(self.end_time))

  def calculate_bill(self, purchased_items):
    bill = 0
    for item in purchased_items:
      bill += self.items[item]
    return bill

#franchise class declarations
class Franchise:
  def __init__(self, address, menus):
    self.address = address
    self.menus = menus
    
  def __repr__(self):
    return self.address

  def available_menus(self, time):
    available = []
    for menu in self.menus:
      if menu.start_time <= time <= menu.end_time:
        available.append(menu)
    return available

#business class declarations
class Business:
  def __init__(self, name, franchises):
    self.name = name
    self.franchises = franchises

#menu objects
brunch_menu = Menu('brunch', brunch, 11, 16)
early_bird_menu = Menu('early bird', early_bird, 15, 18)
dinner_menu = Menu('dinner', dinner, 17, 23)
kids_menu = Menu('kids', kids, 11, 21)
arepas_menu = Menu('arepa', arepa, 10, 20)

#franchise objects
flagship_franchise = Franchise("1232 West End Road", [brunch_menu, early_bird_menu, dinner_menu, kids_menu])

new_franchise = Franchise("12 East Mulberry Street", [brunch_menu, early_bird_menu, dinner_menu, kids_menu])

arepas_place = Franchise("189 Fitzgerald Avenue", arepas_menu)

#business objects
first_business = Business("Basta Fazoolin’ with my Heart", [flagship_franchise, new_franchise])

second_busoness = Business("Take a' Arepa", [arepas_place])

#print(brunch_menu.calculate_bill(['home fries', 'coffee']))

#print(early_bird_menu.calculate_bill(['salumeria plate', 'mushroom ravioli (vegan)']))

check = flagship_franchise.available_menus(12)
print(check)
