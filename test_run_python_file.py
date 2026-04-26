from functions.run_python_file import run_python_file


def test():
    result = run_python_file("calculator", "main.py")
    print(result)
    print("")
    print("Test 1 Finished. Proceeding with Test 2")
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)
    print("")
    print("Test 2 Finished. Proceeding with Test 3")
    print("")

    result = run_python_file("calculator", "tests.py")
    print(result)
    print("")
    print("Test 3 Finished. Proceeding with Test 4")
    print("")

    result = run_python_file("calculator", "../main.py")
    print(result)
    print("")
    print("Test 4 Finished. Proceeding with Test 5")
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    print(result)
    print("")
    print("Test 5 Finished. Proceeding with Test 6")
    print("")

    result = run_python_file("calculator", "lorem.txt")
    print(result)
    print("")


if __name__ == "__main__":
    test()
