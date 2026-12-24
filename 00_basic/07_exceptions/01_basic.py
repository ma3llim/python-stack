chai_menu = {"masala": 30, "ginger": 40}

try:
    chai_menu["elaichi"]
except KeyError as ex:
    print("This key that you are tying to access does not exists", ex)
finally:
    print("Finally Block")
