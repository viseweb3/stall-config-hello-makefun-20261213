import os

ENTRY = "I added 399 lines of config to stall — I'm terrified of what you'll ask me to print after hello world."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
