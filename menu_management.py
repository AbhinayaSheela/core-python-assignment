#Restaurant Menu Management System
def add_item(menu: list, item: str) -> None:
    if item not in menu:
        menu.append(item)
def remove_item(menu: list, item: str) -> None:
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} does not exist in the menu.")
def check_item(menu: list, item: str) -> str:
    if item in menu:
        return f"{item} is available"
    return f"{item} is not available"
def main():
    initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
    add_item(initial_menu, "Tacos")
    remove_item(initial_menu, "Salad")
    print("Updated menu:", initial_menu)
    print("Availability:", check_item(initial_menu, "Pizza"))
if __name__ == "__main__":
    main()