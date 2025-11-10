citys = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']

citys_len = []
for city in citys:
    citys_len.append(len(city))
# print(citys_len)

city_char_long_len = max(citys_len)
city_char_short_len = min(citys_len)
# print(city_char_long_len, city_char_short_len)

city_char_long = []
city_char_short = []
for city in citys:
    # print(city)
    if len(city) == city_char_long_len:
        city_char_long.append(city)
    elif len(city) == city_char_short_len:
        city_char_short.append(city)
# print(city_char_long, city_char_short)

print("Long Name City : ", ' '.join(city_char_long))
print("Short Name City: ", ', '.join(city_char_short))
