j = input("주민등록번호: ")
# j = '020113-3183121'

lst = list(j)
cal1 = int(lst[0])*2 + int(lst[1])*3 + int(lst[2])*4 + int(lst[3])*5 + int(lst[4])*6 + int(lst[5])*7 + int(lst[7])*8 + int(lst[8])*9 + int(lst[9])*2 + int(lst[10])* 3 + int(lst[11])*4 + int(lst[12])*5
cal2 = cal1 % 11
cal3 = 11 - cal2
cal4 = cal3 % 10
print(cal1)
print(cal2)
print(cal3)
print(cal4)
if cal4 == int(lst[-1]):
    print("유효한 주민등록번호입니다")
else:
    print("유효하지않다")