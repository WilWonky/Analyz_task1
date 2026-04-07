import re

addresses = [
    "  г. Москва, ул. Ленина, д. 10  ",
    "г.Казань,ул.Баумана,д.15",
    "  г. Санкт-Петербург, ул. Невский, д. 100  "
]

print("=== СРАВНЕНИЕ ===")

for i, address in enumerate(addresses, 1):
    original = address
    
    address = address.strip() #Удаляем пробелы
    
    address = re.sub(r'(г\.|ул\.|д\.)(?!\s)', r'\1 ', address) #Добавляем пробел после сокращений
    
    address = re.sub(r',\s*', ', ', address) #Добавляем пробел после запятых
    
    address = re.sub(r'\s+', ' ', address) #Обновляем множесвенные пробелы
    
    address = address.strip() #Убирает пробелы по краям
    
    print(f"#{i}")
    print(f"ДО: '{original}'")
    print(f"ПОСЛЕ: '{address}'")
    print()
    