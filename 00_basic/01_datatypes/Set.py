essential_spices = {"cardamon", "ginger", "cinnamon"}
optimal_spices = {"cloves", "ginger", "black pepper"}

all_spices = essential_spices | optimal_spices
print(f"All Spices: {all_spices}")

common_spices = essential_spices & optimal_spices
print(f"Common Spices: {common_spices}")

only_in_essential = essential_spices - optimal_spices
print(f"Only in essential: {only_in_essential}")
