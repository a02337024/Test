
import sys

def main():
    filename = sys.argv[1]
    file = open(filename, "r")

    for line in file:
        line = line.strip()
        value1, value2, value3 = [char.strip() for char in line.split(",")]
        print(value1, value2, value3)
    file.close()
main()