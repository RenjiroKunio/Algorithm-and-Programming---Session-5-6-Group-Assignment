def calculate_total(count):
    ticket_prices = {
        1: 150,   # Economy
        2: 300,   # Business
        3: 500    # First Class
    }

    ticket_names = {
        1: "Economy",
        2: "Business",
        3: "First Class"
    }

    total = 0

    while count > 0:
        print("\nAvailable tickets:")
        for index in ticket_prices:
            print(f"{index}. {ticket_names[index]}: ${ticket_prices[index]}")

        try: 
            choice = int(input("Which ticket do you want to buy? Please select 1, 2, or 3: "))
            if choice in ticket_prices:
                total += ticket_prices[choice]
                count -= 1
            else:
                print("Input Error: Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input: Please enter 1, 2, or 3.")
    

    return total

def main():
    num_of_ticket = int(input("Enter number of ticket you want to buy: "))
    print(calculate_total(num_of_ticket))

main()