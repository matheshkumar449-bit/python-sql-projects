# =====================================================
# PROJECT: Tea Kadai Billing System (Basic Python Project)
# Concepts: dictionary, function, loop, if/else, input validation
# =====================================================

# STEP 1: Menu (item number -> name and price)
menu = {
    1: {"name": "Tea",     "price": 10},
    2: {"name": "Coffee",  "price": 15},
    3: {"name": "Samosa",  "price": 12},
    4: {"name": "Vada",    "price": 8},
    5: {"name": "Bajji",   "price": 10},
    6: {"name": "Biscuit", "price": 5},
}

# Customer vaangura items inga store aagum (item number -> quantity)
cart = {}


# STEP 2: Helper functions
def read_number(prompt, low, high):
    # low to high kulla correct number varra varaikum thirumba keppom
    while True:
        try:
            number = int(input(prompt))
            if low <= number <= high:
                return number
            print(f"  {low} to {high} kulla type pannunga!")
        except ValueError:
            print("  Number mattum type pannunga!")


def get_subtotal():
    total = 0
    for number, qty in cart.items():
        total = total + menu[number]["price"] * qty
    return total


# STEP 3: Menu-la varra ovvoru option-kum oru function
def show_menu():
    print("\n--- TEA KADAI MENU ---")
    print(f"{'No':<4}{'Item':<10}{'Price':>6}")
    print("-" * 20)
    for number, item in menu.items():
        print(f"{number:<4}{item['name']:<10}{item['price']:>6}")


def add_item():
    show_menu()
    number = read_number(f"\n  Item number (1-{len(menu)}): ", 1, len(menu))
    qty = read_number("  Evlo venum (1-50): ", 1, 50)
    # Already cart-la irundha quantity-ah kootturom, illa na pudhusa add pannurom
    cart[number] = cart.get(number, 0) + qty
    print(f"  {qty} x {menu[number]['name']} add aachu!")


def show_cart():
    if not cart:
        print("\nCart kaali-ya irukku.")
        return
    print("\n--- UNGA CART ---")
    print(f"{'No':<4}{'Item':<10}{'Price':>6}{'Qty':>5}{'Amount':>9}")
    print("-" * 34)
    for number, qty in cart.items():
        item = menu[number]
        print(f"{number:<4}{item['name']:<10}{item['price']:>6}{qty:>5}{item['price'] * qty:>9}")
    print("-" * 34)
    print(f"{'Subtotal':<25}{get_subtotal():>9}")


def remove_item():
    if not cart:
        print("\nCart kaali-ya irukku, edhuvum remove panna mudiyaadhu.")
        return
    show_cart()
    number = read_number(f"\n  Remove pannura item number (1-{len(menu)}): ", 1, len(menu))
    if number in cart:
        del cart[number]
        print(f"  {menu[number]['name']} remove aachu.")
    else:
        print("  Andha item cart-la illa.")


def print_bill():
    if not cart:
        print("\nCart kaali-ya irukku, bill poda mudiyaadhu.")
        return

    subtotal = get_subtotal()

    # Rs.100-ku mela vaangina 10% discount
    discount = 0
    if subtotal >= 100:
        discount = subtotal * 10 / 100
    final_amount = subtotal - discount

    print("\n" + "=" * 34)
    print("        TEA KADAI - BILL")
    print("=" * 34)
    for number, qty in cart.items():
        item = menu[number]
        print(f"{item['name']:<10}{item['price']:>4} x {qty:<3}{item['price'] * qty:>12.2f}")
    print("-" * 34)
    print(f"{'Subtotal':<22}{subtotal:>12.2f}")
    if discount > 0:
        print(f"{'Discount (10%)':<22}{'-' + format(discount, '.2f'):>12}")
    print("=" * 34)
    print(f"{'TOTAL (Rs.)':<22}{final_amount:>12.2f}")
    print("=" * 34)
    print("   Nandri! Marubadiyum vaanga!")

    # Bill pottaachu, adutha customer-ku cart-ah clear pannurom
    cart.clear()


# STEP 4: Main menu (program inga dhaan start aagum)
def main():
    while True:
        print("\n===== TEA KADAI BILLING =====")
        print("1. Menu paaru")
        print("2. Item add pannu")
        print("3. Cart paaru")
        print("4. Item remove pannu")
        print("5. Bill podu")
        print("6. Exit")

        choice = input("Unga choice (1-6): ").strip()

        if choice == "1":
            show_menu()
        elif choice == "2":
            add_item()
        elif choice == "3":
            show_cart()
        elif choice == "4":
            remove_item()
        elif choice == "5":
            print_bill()
        elif choice == "6":
            print("Kadai moodiyaachu. Bye bye!")
            break
        else:
            print("Thappu choice. 1 to 6 kulla type pannunga.")


main()
