# Task: Print the list of integers from 1 through n as a string, without spaces.


def print_function(n):
    for i in range(1, n + 1):
        print(i, end="")


def main():
    n = int(input())
    print_function(n)


if __name__ == "__main__":
    main()
