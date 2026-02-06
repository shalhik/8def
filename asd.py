def to_celsius(f):
    s = f - 32
    return 5/9 * s


## Не трогай код ниже этой строки


def test(f):
    c = round(to_celsius(f), 2)
    print(f, "градусов по Фаренгейту — это", c, "градусов по Цельсию")


test(100)
test(88)
test(104)
test(112)

