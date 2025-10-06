test_dict = {"Codingal" : 1 , "is" : 2 , "best" : 2 , "for" : 2, "coding" : 1}

print("THe original dictionary is:" + str(test_dict))

k=2

res=0
for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

print(f"Frequency of {k} is: " + str(res))
