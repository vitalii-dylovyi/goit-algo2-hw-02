def find_min_max(arr):
    """
    Знаходить максимальний та мінімальний елементи в масиві,
    використовуючи метод «розділяй і володарюй».
    
    Args:
        arr: масив чисел довільної довжини
        
    Returns:
        кортеж (мінімум, максимум)
        
    Складність: O(n)
    """
    if not arr:
        raise ValueError("Масив не може бути порожнім")
    
    def divide_and_conquer(left, right):
        """
        Рекурсивна функція для знаходження мінімуму та максимуму
        в підмасиві від індексу left до right включно.
        """
        # Базовий випадок: один елемент
        if left == right:
            return (arr[left], arr[left])
        
        # Базовий випадок: два елементи
        if right - left == 1:
            if arr[left] < arr[right]:
                return (arr[left], arr[right])
            else:
                return (arr[right], arr[left])
        
        # Розділяємо масив навпіл
        mid = (left + right) // 2
        
        # Рекурсивно знаходимо мінімум та максимум для кожної половини
        min_left, max_left = divide_and_conquer(left, mid)
        min_right, max_right = divide_and_conquer(mid + 1, right)
        
        # Об'єднуємо результати
        min_val = min(min_left, min_right)
        max_val = max(max_left, max_right)
        
        return (min_val, max_val)
    
    return divide_and_conquer(0, len(arr) - 1)


# Приклади використання
if __name__ == "__main__":
    # Тест 1: Звичайний масив
    arr1 = [3, 1, 4, 1, 5, 9, 2, 6]
    min_val, max_val = find_min_max(arr1)
    print(f"Масив: {arr1}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    print()
    
    # Тест 2: Один елемент
    arr2 = [42]
    min_val, max_val = find_min_max(arr2)
    print(f"Масив: {arr2}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    print()
    
    # Тест 3: Відсортований масив
    arr3 = [1, 2, 3, 4, 5]
    min_val, max_val = find_min_max(arr3)
    print(f"Масив: {arr3}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    print()
    
    # Тест 4: Відсортований у зворотному порядку
    arr4 = [5, 4, 3, 2, 1]
    min_val, max_val = find_min_max(arr4)
    print(f"Масив: {arr4}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    print()
    
    # Тест 5: Всі елементи однакові
    arr5 = [7, 7, 7, 7]
    min_val, max_val = find_min_max(arr5)
    print(f"Масив: {arr5}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    print()
    
    # Тест 6: Від'ємні числа
    arr6 = [-5, -2, -8, -1, -3]
    min_val, max_val = find_min_max(arr6)
    print(f"Масив: {arr6}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")

