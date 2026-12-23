def Fun():
    def Demo():
        print("Inside Demo")

    return Demo

ret = Fun()
ret()