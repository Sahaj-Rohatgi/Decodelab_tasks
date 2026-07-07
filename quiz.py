def run_quiz():
    score = 0
    
    print("--- The India General Knowledge Quiz ---")
    print("Answer the following 3 questions:\n")

    answer1 = input("1. What is the capital of India? ")
    if answer1.strip().lower() in ["new delhi", "delhi"]:
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is New Delhi.\n")

    answer2 = input("2. What is the national bird of India? ")
    if answer2.strip().lower() == "peacock":
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is the Peacock.\n")

    answer3 = input("3. In which year did India gain independence? ")
    if answer3.strip() == "1947":
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is 1947.\n")

    print("----------------------------------")
    print(f"Quiz Complete! Your final score is: {score} out of 3")

if __name__ == "__main__":
    run_quiz()