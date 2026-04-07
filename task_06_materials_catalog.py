materials = ["Дуб","Берёза","Сосна","Палисандр","Клён"]
print ("Список:", materials)
print ("Первый элемент:", materials[0])
print ("Последний элемент:", materials[-1])
print ("Средние элементы", materials[1:4])

materials.extend(["Ель","Пихта"]) #Добавляем 2 элемента

print ("Обновленный список:", materials)

del materials[1] #Удаляем элемент номер 2

print ("Итоговый список (без элемента №2):", materials)
print ("Длинна списка:", len(materials))
