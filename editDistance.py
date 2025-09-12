import tkinter as tk

def edit_distance_grid(word1, word2):
    """
    Calculates the Levenshtein edit distance between two words using dynamic programming.

    Args:
        word1 (str): The first word.
        word2 (str): The second word.

    Returns:
        list[list[int]]: A 2D list (matrix) representing the dynamic programming
                         table of edit distances.
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize the grid with base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    # Fill the rest of the grid
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if word1[i - 1] == word2[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,        # Deletion
                dp[i][j - 1] + 1,        # Insertion
                dp[i - 1][j - 1] + cost  # Substitution
            )

    return dp


def show_grid(frame, result_lbl, word1, word2):
    """
    Displays the edit distance grid in the Tkinter frame.

    Args:
        frame (tk.Frame): The Tkinter frame where the grid will be displayed.
        result_lbl (tk.Label): The label to display the final result summary.
        word1 (str): The first word.
        word2 (str): The second word.
    """
    dp = edit_distance_grid(word1, word2)

    # Clear any old grid widgets from the frame
    for widget in frame.winfo_children():
        widget.destroy()

    # Add column headers (# + letters of word2)
    headers = ["#"] + list(word2)
    for j, header in enumerate(headers):
        lbl = tk.Label(frame, text=header, width=4, borderwidth=1, relief="solid",
                       font=("Arial", 12, "bold"))
        lbl.grid(row=0, column=j + 1, padx=1, pady=1, sticky="nsew")

    # Add row headers (# + letters of word1) and the grid values
    row_headers = ["#"] + list(word1)
    for i, rh in enumerate(row_headers):
        lbl = tk.Label(frame, text=rh, width=4, borderwidth=1, relief="solid",
                       font=("Arial", 12, "bold"))
        lbl.grid(row=i + 1, column=0, padx=1, pady=1, sticky="nsew")

        for j in range(len(word2) + 1):
            val = dp[i][j]
            bg_color = "#d9ead3" if i == len(word1) and j == len(word2) else "SystemButtonFace"
            font_style = ("Arial", 12, "bold") if bg_color == "#d9ead3" else ("Arial", 12)

            lbl = tk.Label(frame, text=str(val), width=4, borderwidth=1,
                           relief="solid", font=font_style, bg=bg_color)
            lbl.grid(row=i + 1, column=j + 1, padx=1, pady=1, sticky="nsew")

    # Update the final result summary label
    final_distance = dp[len(word1)][len(word2)]
    result_lbl.config(
        text=f"Edit distance between '{word1}' and '{word2}' is {final_distance}"
    )


def main():
    """
    Sets up the Tkinter GUI and runs the main application loop.
    """
    # --- Tkinter Setup ---
    root = tk.Tk()
    root.title("Edit Distance Visualizer")

    # --- Input Area ---
    input_frame = tk.Frame(root)
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="Word 1:", font=("Arial", 12)).grid(row=0, column=0, padx=5)
    entry1 = tk.Entry(input_frame, font=("Arial", 12))
    entry1.grid(row=0, column=1, padx=5)

    tk.Label(input_frame, text="Word 2:", font=("Arial", 12)).grid(row=0, column=2, padx=5)
    entry2 = tk.Entry(input_frame, font=("Arial", 12))
    entry2.grid(row=0, column=3, padx=5)
    
    # --- Grid Display Frame ---
    grid_frame = tk.Frame(root)
    grid_frame.pack(pady=10, padx=10)

    # --- Result Label ---
    result_lbl = tk.Label(root, text="Enter two words to begin.", font=("Arial", 14, "bold"))
    result_lbl.pack(pady=10)

    # --- Compute Function ---
    def compute():
        """
        Wrapper function to get input and trigger the grid display.
        """
        w1 = entry1.get().strip()
        w2 = entry2.get().strip()
        if w1 and w2:
            show_grid(grid_frame, result_lbl, w1, w2)
        elif not (w1 and w2):
            result_lbl.config(text="Please enter both words.")

    btn = tk.Button(input_frame, text="Compute", font=("Arial", 12, "bold"), command=compute)
    btn.grid(row=0, column=4, padx=10)
    
    # --- Start the Application ---
    root.mainloop()


if __name__ == "__main__":
    main()
