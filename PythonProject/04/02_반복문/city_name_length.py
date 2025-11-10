cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
cities_length = [len(city) for city in cities]

longest_length = max(cities_length)
shortest_length = min(cities_length)

longest_list = []
shortest_list = []
for city in cities:
    # print(city, len(city))
    if len(city) == longest_length:
        longest_list.append(city)
    elif len(city) == shortest_length:
        shortest_list.append(city)
    print(longest_list, shortest_list)