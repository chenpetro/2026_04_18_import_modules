# import random
# import file_module
# print(file_module.name)

# from file_module import name as nm
# print(nm)

########################################


import file_module

def hello():
    print("Hello from file.py")


if __name__ == "__main__":
    print(f"This is file: ({__file__})")
    hello()
