num_tc = input()

def similar(in1, in2):
    sl = min(len(in1), len(in2))

    ns = 0

    for n in range(sl):
        if in1[n] == in2[n]:
            ns += 1
        else:
            break

    return ns

for n in range(int(num_tc)):
    to_write = input()
    written = input()
    sug1 = input()
    sug2 = input()
    sug3 = input()


    option1 = len(to_write) - similar(to_write, written)

    print(option1)




    


