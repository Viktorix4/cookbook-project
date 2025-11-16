def read_cookbook(file_path: str) -> dict:
    cook_book = {}
    with open(file_path, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()
            if not dish_name:
                break
            ingredient_count = int(file.readline().strip())
            ingredients = []
            for _ in range(ingredient_count):
                line = file.readline().strip()
                ingredient_name, quantity, measure = line.split(' | ')
                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': int(quantity),
                    'measure': measure
                })
            cook_book[dish_name] = ingredients
            file.readline()
    return cook_book


def get_shop_list_by_dishes(dishes: list, person_count: int, cook_book: dict) -> dict:
    shop_list = {}
    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' не найдено в книге.")
            continue
        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']
            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {'measure': measure, 'quantity': quantity}
    return shop_list


def merge_files(file_names: list, output_file: str):
    file_data = []
    for file_name in file_names:
        with open(file_name, encoding='utf-8') as f:
            lines = f.readlines()
            file_data.append((file_name, len(lines), lines))
    
    file_data.sort(key=lambda x: x[1])

    with open(output_file, 'w', encoding='utf-8') as out:
        for file_name, line_count, lines in file_data:
            out.write(f"{file_name}\n")
            out.write(f"{line_count}\n")
            out.writelines(lines)


def main():
    # === Задание 1 и 2 ===
    cook_book = read_cookbook('recipes.txt')
    
    print("=== ЗАДАНИЕ 1: cook_book ===")
    for dish, ingredients in cook_book.items():
        print(f"{dish}:")
        for ing in ingredients:
            print(f"  {ing}")
    print()

    shop_list = get_shop_list_by_dishes(
        ['Запеченный картофель', 'Омлет'], 2, cook_book
    )
    
    print("=== ЗАДАНИЕ 2: Список покупок ===")
    for ingredient, info in shop_list.items():
        print(f"{ingredient}: {info}")
    print()

    # === Задание 3 ===
    merge_files(['1.txt', '2.txt', '3.txt'], 'merged_result.txt')
    print("=== ЗАДАНИЕ 3: Файлы объединены в 'merged_result.txt' ===")


if __name__ == '__main__':
    main()