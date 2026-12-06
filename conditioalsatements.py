score_1 = int(input())
score_2 = int(input())
total_sum = score_1 + score_2
if (score_1 > 300 or score_2 > 300) and total_sum < 500:
    print("Can team up")
else:
    print("Cannot team up")
