num_examples = input()

for i in range(int(num_examples)):

    number = input()

    #edge case, number has length one
    if len(number) == 1:
        number = int(number)

        if number < 9: 
            print(number+1)
            break
        else:
            print(11)
            break



    # number has even numbr of digitss
    if len(number) % 2 == 0:

        first_half = number[:len(number)//2]
        mirrored = first_half + first_half[::-1]
        if int(mirrored) > int(number):
            print(mirrored)

    # number has uneven number of digits
    else:
        pass