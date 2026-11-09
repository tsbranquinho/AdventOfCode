def inputReader(path):
    file = open(path)
    lines = file.readlines()
    newfile = []
    for line in lines:
        newfile += [line.rstrip("\n")]
    file.close()
    return newfile