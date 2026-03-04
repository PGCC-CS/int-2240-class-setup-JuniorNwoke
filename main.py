# This program asks the user to enter three test scores.
# It calculates the average, determines the letter grade,
# and then tells the student their academic standing.


def calculateAverage(score1, score2, score3):
    # Add the three scores together and divide by 3
    # to find the average.
    average = (score1 + score2 + score3) / 3

    # Round the result to 2 decimal places
    # so the output looks clean and readable.
    return round(average, 2)


def getLetterGrade(average):
    # Decide the letter grade based on the average score.
    # We check from highest to lowest grade.
    if 90 <= average <= 100:
        return 'A'
    elif 80 <= average < 90:
        return 'B'
    elif 70 <= average < 80:
        return 'C'
    elif 60 <= average < 70:
        return 'D'
    else:
        # Anything below 60 is considered failing.
        return 'F'


def getAcademicStanding(letter):
    # Based on the letter grade, determine the
    # student's academic standing.
    if letter == 'A':
        return 'Excellent'
    elif letter == 'B':
        return 'Good'
    elif letter == 'C':
        return 'Satisfactory'
    elif letter == 'D':
        return 'Needs Improvement'
    else:
        # If the letter grade is F, the student is failing.
        return 'Failing'


def main():
    # Create an empty list to store the test scores.
    scores = []

    # Ask the user to enter three test scores.
    # The loop runs 3 times (for test 1, 2, and 3).
    for i in range(1, 4):
        while True:
            try:
                # Ask the user for a score.
                score = float(input(f"Enter test score {i}: "))

                # Make sure the score is between 0 and 100.
                if 0 <= score <= 100:
                    scores.append(score)
                    break  # Exit the loop if the input is valid.
                else:
                    print("Invalid input. Score must be between 0 and 100.")

            # If the user enters something that is not a number,
            # this will catch the error and ask again.
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

    # Now that we have all three scores,
    # calculate the average.
    average = calculateAverage(scores[0], scores[1], scores[2])

    # Determine the letter grade based on the average.
    letter = getLetterGrade(average)

    # Determine the academic standing from the letter grade.
    standing = getAcademicStanding(letter)

    # Display the final results in a clear format.
    print(f"\nAverage score: {average}")
    print(f"Letter grade: {letter}")
    print(f"Academic Standing: {standing}")


# This makes sure the program runs only when
# the file is executed directly (not imported).
if __name__ == "__main__":
    main()