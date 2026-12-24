# file = open("00_basic/07_exceptions/test.txt", "w")

# try:
#     file.write("Masala chai - 2 cups")
# finally:
#     file.close()

with open("00_basic/07_exceptions/test.txt", "w") as file:
    file.write("Ginger Chai - 4 Cups")
