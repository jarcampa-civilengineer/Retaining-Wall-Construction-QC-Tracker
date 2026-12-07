from datetime import datetime

def prompt_text(label, allow_blank=False):
    while True:
        value = input(label).strip()
        if value or allow_blank:
            return value
        print("This field is required.")

def prompt_float(label):
    while True:
        try:
            return float(input(label).strip())
        except ValueError:
            print("Enter a valid number.")

def prompt_date(label):
    while True:
        value = input(label).strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Use YYYY-MM-DD format.")

def prompt_choice(label, choices):
    while True:
        print(f"{label}: " + " / ".join(choices))
        value = input("> ").strip()
        match = next((item for item in choices if item.lower() == value.lower()), None)
        if match:
            return match
        print("Choose one of the listed options.")
