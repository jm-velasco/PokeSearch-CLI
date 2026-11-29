from pokesearch.search import search

def input_to_int_maybe(input:str):
    try:
        input_int = int(input)
        return input_int
    except ValueError:
        return -1

def main() -> int:
    
    print("Welcome to PokeSearch CLI!")
    
    while True:

        input_string = input("Search a Pokemon with its name or id! Enter q to quit: ")
        if input_string == "q":
            break
        input_string = input_string.lower()
        input_int = input_to_int_maybe(input_string)
        if  input_int == -1:
            print(search(input_string))
        else:
            print(search(id=input_int))
            
    return 0