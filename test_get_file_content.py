from functions.get_file_content import get_file_content


def test():
    result = get_file_content("calculator", "lorem.txt")
    if len(result) >= 10000 and len(result) <= 20000 and "truncated at" in result:
        print("Passed truncated Check")
    else:
        print("didnt Pass truncated check")
    
    result = get_file_content("calculator", "main.py")
    print("")
    print(result)
    print("")

    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)
    print("")
    
    result = get_file_content("calculator", "/bin/cat")
    print(result)
    print("")

    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)
    print("")


if __name__ == "__main__":
    test()
