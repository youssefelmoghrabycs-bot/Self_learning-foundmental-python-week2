



stack = []

# Push 
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after push:", stack)

# Peek (عرض آخر عنصر بدون حذفه)
print("Top element:", stack[-1])

# Pop (حذف آخر عنصر) 
removed = stack.pop()
print("Removed element:", removed)

print("Stack after pop:", stack)

# إضافة عنصر جديد
stack.append(40)
print("After adding 40:", stack)


