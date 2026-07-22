# Import the random module to generate random numbers
import random

# Store the file name used to save player scores
SCORE_FILE = "scoreboard.txt"


# Load all saved scores from the file
def load_scores():

    # Create an empty dictionary to store scores
    scores = {}

    try:
        # Open the score file in read mode
        with open(SCORE_FILE, "r") as file:

            # Read the file line by line
            for line in file:

                # Check if the line contains valid data
                if ":" in line:

                    # Separate player name and score
                    name, score = line.strip().split(":")

                    # Store score as an integer value
                    scores[name] = int(score)

    # Handle the case when the file does not exist
    except FileNotFoundError:
        pass

    # Return the dictionary containing all scores
    return scores


# Save a player's score if it is a new high score
def save_score(name, attempts):

    # Load existing scores
    scores = load_scores()

    # Save only if player is new or achieved a better score
    if name not in scores or attempts < scores[name]:

        # Update player's score
        scores[name] = attempts

        print(f"\n🏆 New High Score! Completed in {attempts} attempts.")

        # Open the file in write mode
        with open(SCORE_FILE, "w") as file:

            # Write updated scores back to the file
            for user, score in scores.items():
                file.write(f"{user}:{score}\n")


# Display difficulty options and return selected settings
def get_difficulty():

    print("\n🌟 -------- DIFFICULTY LEVELS -------- 🌟")
    print("1. Easy   (Range: 1-50   | Oxygen Tanks: 10)")
    print("2. Medium (Range: 1-100  | Oxygen Tanks: 7)")
    print("3. Hard   (Range: 1-200  | Oxygen Tanks: 5)")

    # Keep asking until the user enters a valid option
    while True:

        # Take user input and remove extra spaces
        choice = input("\nSelect difficulty (1/2/3): ").strip()

        # Return maximum range and attempts for Easy mode
        if choice == "1":
            return 50, 10

        # Return maximum range and attempts for Medium mode
        elif choice == "2":
            return 100, 7

        # Return maximum range and attempts for Hard mode
        elif choice == "3":
            return 200, 5

        # Display error message for invalid input
        else:
            print("❌ Invalid input! Please enter 1, 2, or 3.")


# Main game function
def play_game(player_name):

    print("\n🚀 ============================================ 🚀")
    print("        SPACE MISSION : RETURN TO EARTH")
    print("🚀 ============================================ 🚀")

    print("\n👩‍🚀 You are an astronaut on a mission in deep space.")
    print("🛰️ Suddenly, your spaceship's control system gets locked.")
    print("⚠️ Oxygen levels are decreasing rapidly!")
    print("🔐 Guess the correct security code to return safely to Earth.")

    # Get selected difficulty settings
    max_num, max_attempts = get_difficulty()

    # Generate a random secret number
    secret_number = random.randint(1, max_num)

    # Initialize attempt counter
    attempts = 0

    print(f"\n🎯 Security code generated between 1 and {max_num}.")
    print(f"🫧 Available Oxygen Tanks: {max_attempts}")

    # Continue until all attempts are used
    while attempts < max_attempts:

        try:
            # Take user guess and convert it into an integer
            guess = int(
                input(
                    f"\nAttempt [{attempts + 1}/{max_attempts}] | Enter Security Code: "
                )
            )

        # Handle invalid non-numeric input
        except ValueError:
            print("❌ Invalid input! Enter numbers only.")
            continue

        # Increase the attempt counter
        attempts += 1

        # Calculate remaining attempts
        remaining = max_attempts - attempts

        # Check if the guess is correct
        if guess == secret_number:

            print(f"\n🎉 Congratulations Captain {player_name}!")
            print(
                f"✅ You unlocked the spaceship system in {attempts} attempts."
            )
            print("🌍 Mission Successful!")
            print("🚀 The spaceship is returning safely to Earth.")

            # Save player's high score
            save_score(player_name, attempts)

            # Exit the function after winning
            return

        # Check if the guess is smaller than the secret number
        elif guess < secret_number:

            # Calculate how far the guess is from the answer
            difference = secret_number - guess

            # Give a close hint if the difference is small
            if difference <= 3:
                print("🔥 Very Close! Try a slightly larger number.")
            else:
                print("📉 Too Low! Try a larger number.")

        # This block runs if the guess is greater than the secret number
        else:

            # Calculate the difference
            difference = guess - secret_number

            # Give a close hint
            if difference <= 3:
                print("🔥 Very Close! Try a slightly smaller number.")
            else:
                print("📈 Too High! Try a smaller number.")

        # Display oxygen warnings if attempts are remaining
        if remaining > 0:

            print(f"🫧 Oxygen Tanks Remaining: {remaining}")

            # Critical warning
            if remaining <= 2:
                print("🚨 WARNING! Oxygen levels are critically low!")

            # Medium warning
            elif remaining <= 4:
                print("😅 Captain, oxygen is decreasing!")

            # Normal encouragement message
            else:
                print("🤖 Spaceship AI: Keep trying, Captain!")

    # This block runs if the player loses the game
    print("\n💀 ========== MISSION FAILED ========== 💀")
    print("Oxygen has completely run out.")
    print(f"🔐 The correct security code was: {secret_number}")
    print("🚀 The spaceship is now drifting in space...")


# Display all saved player scores
def display_scoreboard():

    # Load scores from the file
    scores = load_scores()

    print("\n🏆 ========== SCOREBOARD ========== 🏆")

    # Check whether the scoreboard is empty
    if not scores:
        print("No records found yet. Be the first astronaut!")

    else:

        # Sort players according to the lowest number of attempts
        sorted_scores = sorted(
            scores.items(),
            key=lambda item: item[1]
        )

        # Display ranking numbers automatically
        for index, (name, score) in enumerate(
                sorted_scores,
                start=1):

            print(f"{index}. {name} ➜ {score} attempts")

    print("========================================")


# Main program controller
def main():

    print("===================================================")
    print("🚀 WELCOME TO SPACE MISSION : RETURN TO EARTH 🚀")
    print("===================================================")

    # Take player name input
    player_name = input(
        "\nEnter Astronaut Name: "
    ).strip().capitalize()

    # Assign default name if input is empty
    if not player_name:
        player_name = "Guest_Astronaut"

    print(f"\n👩‍🚀 Welcome Captain {player_name}!")

    # Keep displaying menu until player exits
    while True:

        print("\n🌌 ------------ MAIN MENU ------------ 🌌")
        print("1. Start Mission")
        print("2. View Scoreboard")
        print("3. Exit")

        # Take menu choice from user
        choice = input(
            "\nChoose an option (1/2/3): "
        ).strip()

        # Start the game
        if choice == "1":
            play_game(player_name)

        # Display saved scores
        elif choice == "2":
            display_scoreboard()

        # Exit the game
        elif choice == "3":

            print(
                f"\n👋 Thank you for playing, Captain {player_name}!"
            )
            print("🌍 Safe travels back to Earth!")
            break

        # Handle invalid menu input
        else:
            print("❌ Invalid option. Please try again.")


# Execute the main function only when this file is run directly
if __name__ == "__main__":
    main()