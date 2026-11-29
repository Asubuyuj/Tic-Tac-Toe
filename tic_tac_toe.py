#creating basic 4x4 grid
maingrid = [[str(row*3 + col + 1) for col in range(3)] for row in range(3)]





for index, row in enumerate(maingrid):
    print(" | ".join(row))
    if index < 2:
        print(9*"-")


