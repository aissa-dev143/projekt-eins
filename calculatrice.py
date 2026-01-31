print("اختر العملية:")
print("1: جمع (+)")
print("2: طرح (-)")
print("3: ضرب (*)")
print("4: قسمة (/)")

choice = input("(1/2/3/4) ادخل رقم العملية: ")

num1 = float(input("ادخل الرقم الاول: "))
num2 = float(input("ادخل القم الثاني: "))

if choice == '1':
    result = num1 + num2
    print("النتيحة =", result)
elif choice == '1':
    result = num1 + num2
    print("النتيحة =", result)
elif choice == '1':
    result = num1 + num2
    print("النتيحة =", result)
elif choice == '1':
    if num2 !=0:
        result = num1 / num2
        print("النتيحة =", result)
    else:
        print("خطا: القسمة على صفر غير ممكنة")
else:
    print("اختيار غير صالح")
