import os
def shutdown():
    user_input = input("Do you want to shut down the system? (Yes/No): ")
    if user_input == "yes":
        print("Shutting down the system...")
        os.system('shutdown /s /t 1')
    elif user_input == "no":
        print("Abort shutdown.")
    else:
        print("Sorry.")
shutdown()

