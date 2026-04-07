price = float (input ("Введите цену товара: "))
quantity = int (input ("Введите кол-во товара: "))

total = price * quantity #Размер скидки

print(f"сумма до скидки: {total}")

#Размер скидки
if total < 1000:
    discount = 0
elif total <= 5000:
    discount = 5
else:
    discount = 10

Sym_discount = total * discount / 100 #Сумма скидки
total_after = total - Sym_discount #Итоговая сумма

print (f"Размер скидки: {discount}")
print (f"Сумма скидки: {Sym_discount}")
print (f"Итоговая сумма: {total_after}")
