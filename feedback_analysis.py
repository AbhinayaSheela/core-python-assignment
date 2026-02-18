#Customer Feedback Analysis
def calculate_positive_feedback(ratings: list) -> float:
    if not ratings:
        return 0
    positive = [r for r in ratings if r >= 4]
    percentage = (len(positive) / len(ratings)) * 100
    return round(percentage, 2)
def main():
    ratings = [3, 4, 4, 5, 1, 2, 1, 5]
    percentage = calculate_positive_feedback(ratings)
    if percentage == 0:
        print("No ratings available.")
    else:
        print(f"Positive Feedback: {percentage}%")
if __name__ == "__main__":
    main()