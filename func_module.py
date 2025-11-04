import next_func_module

def train_func(data: str, val1: int, cal2: int):

    print(data)
    sum = val1 + cal2

    next_func_module.next_func()

    print(sum)
    return data + str(sum)

