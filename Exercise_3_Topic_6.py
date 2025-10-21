import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def print_directory_structure(path: Path, indent: int = 0):
    items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))

    for item in items:
        prefix = "|  " * indent + "┣━ "

        if item.is_dir():
            print(f"{prefix}{Fore.BLUE}{item.name}{Style.RESET_ALL}")
            print_directory_structure(item, indent + 4)
        else:
            print(f"{prefix}{Fore.GREEN}{item.name}{Style.RESET_ALL}")

def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Error: Specify a directory path as an argument.{Style.RESET_ALL}")
        print(f"Example: python hw_03.py /path/to/directory")
        sys.exit(1)

    directory_path = Path(sys.argv[1])

    if not directory_path.exists():
        print(f"{Fore.RED}Error: The specified path does not exist!{Style.RESET_ALL}")
        sys.exit(1)

    if not directory_path.is_dir():
        print(f"{Fore.RED}Error: The specified path is not a directory!{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.YELLOW}Directory structure: {directory_path}{Style.RESET_ALL}\n")
    print_directory_structure(directory_path)

if __name__ == "__main__":
    main()
