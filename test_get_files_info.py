from functions.get_files_info import get_files_info

def main():
    tests = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
    ]

    for test in tests:
        print("Result for current directory")
        result = get_files_info(test[0], test[1])
        print(f"{result}\n")

if __name__ == "__main__":
    main()
