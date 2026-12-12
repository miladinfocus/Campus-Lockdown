from datetime import datetime

def audit(event, details=""):
    try:
        with open("audit_log.txt", "a") as file:
            file.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " - " + event + " - " + details + "\n")
    except OSError:
        print("Could not write audit log.")

def choose(options):
    while True:
        for i, option in enumerate(options, 1):
            print(str(i) + ". " + option)
        try:
            number = int(input("Choose: "))
            if 1 <= number <= len(options):
                return number
        except ValueError:
            pass
        print("Invalid choice. Try again.")
        audit("INPUT_INVALID", "FAIL")
