dict_ = {"I": 7, "like": 7, "to": 4, "play": 7, "video": 2, "games": 7}

print("The original dictionary is: " + str(dict_))
a = 7

result = 0

for key in dict_:
    if dict_[key] == a:
        result = result + 1

print("The frequency of A is: " + str(result))