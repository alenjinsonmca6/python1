my_dict = {'alen': 2, 'basil': 4, 'nixson': 6}


ascending_order = dict(sorted(my_dict.items(), key=lambda item: item[1]))


descending_order = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))


print("ascending_order:", ascending_order)
print("descending_order:", descending_order)

