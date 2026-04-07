student_name = "Мараков Роман"  #ФИО
group_number = 501 #Номер группы
project_name = "ЖК Свет" #Название объекта  
floors = 18 #Этажность
height = 3.5 #Высота
is_residential = True #Тип
construction_year = 2011 #Год построй

total_height = floors * height #Считаем общую высоту

print(f"== ПАСПОРТ СТРОИТЕЛЬНОГО ОБЪЕКТА ==\n"
      f"Составитель: {student_name}\n"
      f"Группа: {group_number}\n"
      f"Объект: {project_name}\n"
      f"Этажность: {floors} этажей\n"
      f"Высота: {total_height} м\n"
      f"Тип: {'Жилой' if is_residential else 'Нежилой'}\n"
      f"Год постройки: {construction_year}")

# Вымышленный
# Захотелось
