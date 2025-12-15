# input = 5
# output = 0 1 1 2 3 5 8
# output = 1 2 3 4 5
# arrr = [1, 2, 5, 3, 48, 60, 90, 2, 5, 90]


arrr = [10, 5, 8, 20, 15, 5, 20]


def curried_add(a):
    def inner_add(b):
        def inner_add2(c):
            return a + b + c
        return inner_add2
    return inner_add



print(curried_add(10)(12)(23))


def find_second_largest(arr):
    l = 0
    sl = 0
    for v in arr:
        if v > l:
            sl = l
            l = v
        if v > sl and v < l:
            sl = v

    print("second largest is", sl)


# find_second_largest(arr=arrr)


def get_set_output_recursive(
    n: int,
    _n: int = 0,
    a: int = 0,
    b: int = 1,
):
    if _n == (n + 2):
        return
    if _n <= 1:
        print(_n)
    else:
        c = a + b
        a = b
        b = c
        print(c)
    get_set_output_recursive(n=n, _n=_n + 1, a=a, b=b)


# get_set_output_recursive(5)


def get_set_output(n: int):
    a = 0
    b = 1
    for i in range(n + 2):
        if i <= 1:
            print(i)
            continue
        else:
            c = a + b
            a = b
            b = c
            print(c)


# get_set_output_recursive(5)

dayDic = {
    "SAT": "saturday",
    "SUN": "sunday",
    "MON": "monday",
    "TUE": "tuesday",
    "WED": "wednesday",
    "THU": "thursday",
    "FRI": "friday",
}


def returner(day):
    try:
        if dayDic[day]:
            print(f"Today is {dayDic[day]}")
    except:
        pass


# returner("SUN")
