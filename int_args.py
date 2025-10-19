import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python test.py <number>")
        return
    try:
        n = int(sys.argv[1])
        print(f"Input argument: {n}")
    except ValueError:
        print("Please provide a valid integer.")

if __name__ == "__main__":
    main()