from functions.get_file_content import get_file_content

def main():
    tests = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    for test in tests:
        print("Result for current file")
        result = get_file_content(test[0], test[1])
        print(f"{result}\n")

if __name__ == "__main__":
    main()
