chai_order = dict(type="Masala Chai", size="Large", sugar=2)
# print(f"Chai Order: {chai_order}")

chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"
chai_recipe["sugar"] = 2

# print(f"Recipe Base: {chai_recipe['base']}")
# print(f"Recipe Liquid: {chai_recipe['liquid']}")
# del chai_recipe["liquid"]
# print(f"Recipe: {chai_recipe}")

print(f"Order Details (keys): {chai_recipe.keys()}")
print(f"Order Details (Values): {chai_recipe.values()}")

chai_node = chai_order.get("customer_note", "no note")
print(f"Customer Note: {chai_node}")
