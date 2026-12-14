def calculate_average(score1, score2, score3):
    average = (score1 + score2 + score3) / 3
    return average


result = calculate_average(15, 18, 12)

print("Average:", result)

if result >= 10:
    print("Pass")
else:
    print("Fail")