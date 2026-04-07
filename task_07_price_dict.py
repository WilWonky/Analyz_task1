materials = {
    "Дуб": 1500,
    "Берёза": 700,
    "Сосна": 5000,
    "Палисандр": 1200,
    "Клён": 800
}
print ("Список:", materials)

#Обновляем список
materials["Ель"] = 600
materials["Пихта"] = 1100
print ("Обновленный список:", materials)

materials["Клён"] *= 1.10 #Скидка

del materials["Палисандр"] #Удаляем материал

print("Итоговый список:", materials)
print("Средняя цена:", sum(materials.values()) / len(materials))
