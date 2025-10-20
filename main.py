"""
Lab 7 – Character Generator for a Text-Based Adventure Game
Author: Your Name
Date: October 2025

Description:
This program generates a simple dungeon room made of "X" (safe spots)
and "O" (traps) characters. The user chooses the room size, and the
program uses nested loops to build the grid.

Rules:
- 'O' appears where the row number is divisible by the column number.
- 'X' appears otherwise.
- The program repeats until the user decides to stop.
- Invalid or negative inputs are handled gracefully.
"""

def display_room(size):
    """
    Displays a dungeon room of given size using 'X' and 'O'.

    Args:
        size (int): The size (rows and columns) of the square dungeon.

    Returns:
        None
    """
    for row in range(1, size + 1):
        for col in range(1, size + 1):
            # 'O' where row is divisible by column, 'X' otherwise
            if row % col == 0:
                print("O", end=" ")
            else:
                print("X", end=" ")
        print()  # move to next row after each line


def main():
    """
    Main function to control user interaction, input validation,
    and repetition of the program.
    """
    while True:  # outer loop to repeat program if user wishes
        while True:  # inner loop for input validation
            try:
                size = int(input("Enter the room size (positive integer): "))
                if size <= 0:
                    raise ValueError("No result with an input less than or equal to zero!")
                break  # exit inner loop if valid input
            except ValueError as ve:
                # print the custom or standard error message
                print("Invalid Input!" if "less than" not in str(ve) else ve)

        # display the dungeon room
        print("\nYour dungeon room:\n")
        display_room(size)

        # ask user if they want to repeat
        while True:
            repeat = input("\nWould you like to generate another room? (Y/N): ").strip().lower()
            if repeat == 'y':
                break  # repeat program
            elif repeat == 'n':
                print("End")
                return  # stop the program
            else:
                print("Please enter 'Y' or 'N' only.")


# Run the main function
if __name__ == "__main__":
    main()
