def main(input_str: str) -> str:
    # Разбиваем строку на части
    parts = input_str.split()
    
    # Проверяем, что строка содержит ровно три элемента
    if len(parts) != 3:
        raise Exception("Некорректный формат ввода")
    
    # Извлекаем числа и оператор
    a = int(parts[0])
    operator = parts[1]
    b = int(parts[2])
    
    # Проверка диапазона чисел
    if not (1 <= a <= 10) or not (1 <= b <= 10):
        raise Exception("Числа должны быть в диапазоне от 1 до 10")
    
    # Выполнение операции
    if operator == '+':
        result = a + b
    elif operator == '-':
        result = a - b
    elif operator == '*':
        result = a * b
    elif operator == '/':
        if b == 0:
            raise Exception("Деление на ноль")
        result = a // b
    else:
        raise Exception("Некорректный оператор")
    
    return str(result)

# Пример использования
if __name__ == "__main__":
    try:
        input_str = input("Input: ")
        output = main(input_str)
        print("Output:", output)
    except Exception as e:
        print("throws Exception", str(e))












