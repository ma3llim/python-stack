import threading
import time


def take_orders():
    for i in range(1, 4):
        print(f"Taking Order for x{i}")
        time.sleep(2)


def brew_chai():
    for i in range(1, 4):
        print(f"Brew Chai for x{i}")
        time.sleep(3)


# Create the thread
take_orders_thread = threading.Thread(target=take_orders)
brew_chai_thread = threading.Thread(target=brew_chai)

take_orders_thread.start()
brew_chai_thread.start()

# wait for both thread to finish or complete
take_orders_thread.join()
brew_chai_thread.join()


print(f"All Orders taken and chai brewed")
