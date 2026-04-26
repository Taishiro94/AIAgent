from functions.get_files_info import get_files_info

def main():
    r1 =  get_files_info("calculator", ".")
    print(F"Results for current directory:\n{r1}")
    r2 = get_files_info("calculator", "pkg")
    print(f"Result for 'pkg' directory:\n{r2}")
    r3 = get_files_info("calculator", "/bin")
    print(f"Result for '/bin' directory:\n{r3}")
    r4 = get_files_info("calculator", "../")
    print(f"Result for '../' directory:\n{r4}")

main()