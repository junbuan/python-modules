import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program namne: {sys.argv[0]}")
    print(f"Arguements received {len(sys.argv)-1}")
    # for i in range(1, len(sys.argv)-1):
    #     print(f"Arguement {i}: {sys.argv[i]}")
    for i, arg in enumerate(sys.argv[1:], start=1):
        print(f"Arguement {i}: {arg}")
    print(f"Total arguements: {len(sys.argv)}")


if __name__ == "__main__":
    main()
