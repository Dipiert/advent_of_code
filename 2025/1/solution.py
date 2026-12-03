def main():
    with open("sample.txt", "r") as file:
        ls = file.readlines()
    
    ls = [line.strip() for line in ls]
    zeroes = 0
    dial = 50
    for l in ls:
        if l[0] == "L":
            if (dial - int(l[1:])) % 100 == 0:
                zeroes += 1
            dial = (dial - int(l[1:])) % 100
        elif l[1] == "R":
            if (dial + int(l[1:])) % 100 == 0:
                zeroes += 1                
            dial = (dial + int(l[1:])) % 100

        # for l in ls:    
        #     if l[0] == "L":
        #         dial -= int(l[1:])
        #         if dial < 0:
        #             dial += 100
        #         if dial == 0:
        #             zeroes += 1
        #     elif l[0] == "R":
        #         dial += int(l[1:])
        #         if dial >= 100:
        #             dial -= 100
        #         if dial == 0:
        #             zeroes += 1
    print(zeroes)

if __name__ == '__main__':
    main()