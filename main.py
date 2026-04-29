from src.app.chains import extract_personal_details


def main():
    print("Welcome to the Conversational Form!")
    text = "Hi, I'm John Doe from Berlin. My email is john@example.com and I speak english."
    result = extract_personal_details(text)
    print(result)

 

if __name__ == "__main__":
    main()
