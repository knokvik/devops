import datetime

def greet():
    now = datetime.datetime.now()
    print("Hello from GitHub Actions!")
    print(f"Script ran successfully at: {now}")

if __name__ == "__main__":
    greet()
