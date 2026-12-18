
score = int(input("CET4成绩是多少："))

#assert 0 <= score <= 650

print(f"你的CET4成绩是：{score}")


if not ( 0 <= score <= 650):
    raise AssertionError("成绩不在分数范围内")