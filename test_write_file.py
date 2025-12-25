from functions.write_file import write_file

def main():
    tests = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/tmp.txt", "this should not be allowed"),
    ]

    for test in tests:
        print("Result for current file")
        result = write_file(test[0], test[1], test[2])
        print(f"{result}\n")

if __name__ == "__main__":
    main()
