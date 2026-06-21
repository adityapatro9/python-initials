def wrapper_around(orig_func):
    def inner():
        print('Process Started')
        orig_func()
        print('Process Ended')

    return inner()


@wrapper_around
def summation():
    return 'Hello'


summation()


def make_pretty(func):
    def inner():
        print("I got decorated")
        func()

    return inner


@make_pretty
def ordinary():
    return "I am ordinary"


ordinary()
