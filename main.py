
# 12
def juft_raqamlar(boshlangich, yakuniy):
    for i in range(boshlangich, yakuniy + 1):
        if i % 2 == 0:
            print(i, end=" ")
    print()


def foydalanuvchi_info(ism, yosh, shahar):
    print( ism  , yosh,  shahar  )



# 13
def faktorial(n):
    if n < 0:
        return 0
    natija = 1
    for i in range(1, n + 1):
        natija *= i
    return natija


print(faktorial(5))
print(faktorial(-3))
