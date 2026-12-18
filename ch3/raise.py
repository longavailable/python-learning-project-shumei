age = int(input("请输入年龄："))
if age < 0:
    raise ValueError("年龄不能小于0")
print(f"你的年龄是：{age:>2}")

try:
    num = 1/0
except Exception as e:
# except
    print("分母不能为0")
    raise