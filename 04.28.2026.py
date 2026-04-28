'''
name_list = ["Ali",  "Aysu", "Aysel", "Ada"]
age_list = [10, 25, 15]
for ad, yash in zip(name_list, age_list):
    print(f"ad: {ad}, yas-{yash}")
    '''

'''
score1 = [55, 67. 34, 88]
score2 = [50, 65, 99, 66]
for s1,s2 in zip(score1, score2):
    if s1>60 and s2>60:
        print(f"{s1} ve {s2}")
    elif s1>60:
        print(f"{s1}")
    elif s2>60:
        print(f"{s2}")
'''


test_list = [66, 77, 88]
test_list2 = [22, 33, 44]

for tl1, tl2 in zip(test_list, test_list2):
    if tl1 > tl2:
        print(f" {tl1} daha böyükdür")
    else:
        print(f" {tl2} daha böyükdür")