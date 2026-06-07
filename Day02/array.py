# إنشاء Array (List) فاضية
numbers = []

# إضافة عناصر للـ Array
numbers.append(10)  # إضافة 10
numbers.append(20)  # إضافة 20
numbers.append(30)  # إضافة 30
# طباعة الـ Array بعد الإضافة
print("After adding:", numbers)
# الوصول لعناصر بالـ index
print("First element:", numbers[0])  # أول عنصر
print("Second element:", numbers[1]) # ثاني عنصر

# تعديل عنصر داخل الـ Array
numbers[1] = 25  # تغيير 20 إلى 25
print("After update:", numbers)

# حذف آخر عنصر
numbers.pop()
print("After pop:", numbers)
