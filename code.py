sec = []

while True:
    num = input("enter the number:  ")
    if not num.isdigit():
        print("error : enter a number")
    else:
        num = int(num)
        sec.append(num)
        break


def add(a):
    z = 3 * a + 1
    return z


def divide(a):   
    z = a // 2
    return z


while True:
    if num % 2 == 0:
        print("its even")
        num = divide(num)
        sec.append(num)
        print(f"result n/2 : {num}")
    elif num == 1:
        print("collatz conjecture proved")
        print("success")
        break
    else:
        print("odd")
        num = add(num)
        sec.append(num)
        print(f"result 3(n) + 1: {num}")
