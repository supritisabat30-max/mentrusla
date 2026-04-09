import datetime
import os
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# Data file for persistence
data_file = 'period_data.txt'

# Default cycle length in days
cycle_length = 28

# Questions to ask if period is missed
missed_questions = [
    "Have you experienced acne recently?",
    "Do you suspect PCOS (Polycystic Ovary Syndrome)?",
    "Have you been under a lot of stress?",
    "Have you had significant weight changes?",
    "Have you changed your diet or exercise routine?"
]

last_period = None

def load_data():
    """Load the last period date from file."""
    global last_period
    if os.path.exists(data_file):
        try:
            with open(data_file, 'r') as f:
                date_str = f.read().strip()
                if date_str:
                    last_period = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            messagebox.showerror("Error", "Error loading data. Starting fresh.")

def save_data():
    """Save the last period date to file."""
    if last_period:
        with open(data_file, 'w') as f:
            f.write(last_period.strftime('%Y-%m-%d'))

def log_period():
    """Log a new period date."""
    global last_period
    date_str = simpledialog.askstring("Log Period", "Enter the start date of your last period (YYYY-MM-DD):")
    if date_str:
        try:
            last_period = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            save_data()
            messagebox.showinfo("Success", "Period logged successfully!")
            update_status()
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Please use YYYY-MM-DD.")

def check_status():
    """Check if period is on track or missed."""
    if last_period is None:
        messagebox.showwarning("No Data", "No period data available. Please log your period first.")
        return

    today = datetime.date.today()
    days_since = (today - last_period).days

    if days_since > cycle_length + 7:  # Allow some buffer
        msg = f"It's been {days_since} days since your last period. It might be missed.\n\nPlease answer the following questions (this is not medical advice):"
        messagebox.showinfo("Missed Period", msg)
        answers = []
        for question in missed_questions:
            answer = messagebox.askyesno("Question", question)
            answers.append(answer)
        
        # Simple analysis
        possible_reasons = []
        if answers[0]: possible_reasons.append("Acne")
        if answers[1]: possible_reasons.append("PCOS")
        if answers[2]: possible_reasons.append("Stress")
        if answers[3]: possible_reasons.append("Weight changes")
        if answers[4]: possible_reasons.append("Diet or exercise changes")
        
        if possible_reasons:
            result = "Possible reasons based on your answers: " + ", ".join(possible_reasons)
        else:
            result = "No specific reasons indicated from your answers."
        result += "\n\nPlease consult a healthcare professional for proper advice."
        messagebox.showinfo("Results", result)
    else:
        days_left = cycle_length - days_since
        msg = f"You're on track. Approximately {days_left} days until next expected period."
        messagebox.showinfo("Status", msg)

def update_status():
    """Update the status display."""
    if last_period:
        today = datetime.date.today()
        days_since = (today - last_period).days
        if days_since <= cycle_length:
            progress = (days_since / cycle_length) * 100
            progress_bar['value'] = progress
            status_label.config(text=f"Days since last period: {days_since}")
        else:
            progress_bar['value'] = 100
            status_label.config(text=f"Period might be late! Days: {days_since}")
    else:
        progress_bar['value'] = 0
        status_label.config(text="No period logged yet.")

def animate_progress():
    """Simple animation for progress bar."""
    if progress_bar['value'] < 100:
        progress_bar['value'] += 1
        root.after(50, animate_progress)  # Animate over time

def main():
    """Main GUI."""
    global root, progress_bar, status_label
    load_data()
    root = tk.Tk()
    root.title("Period Tracker")
    root.geometry("400x300")
    root.configure(bg='#f0f0f0')

    # Title
    title_label = tk.Label(root, text="🌸 Period Tracker", font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#d63384')
    title_label.pack(pady=10)

    # Status
    status_label = tk.Label(root, text="", font=("Arial", 12), bg='#f0f0f0')
    status_label.pack(pady=5)

    # Progress bar
    progress_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
    progress_bar.pack(pady=10)

    # Buttons
    button_frame = tk.Frame(root, bg='#f0f0f0')
    button_frame.pack(pady=20)

    log_button = tk.Button(button_frame, text="Log Period", command=log_period, width=15, bg='#4CAF50', fg='white', font=("Arial", 12))
    log_button.grid(row=0, column=0, padx=10)

    check_button = tk.Button(button_frame, text="Check Status", command=check_status, width=15, bg='#2196F3', fg='white', font=("Arial", 12))
    check_button.grid(row=0, column=1, padx=10)

    exit_button = tk.Button(root, text="Exit", command=root.quit, width=15, bg='#f44336', fg='white', font=("Arial", 12))
    exit_button.pack(pady=10)

    # Initial update
    update_status()

    # Start animation if on track
    if last_period:
        today = datetime.date.today()
        days_since = (today - last_period).days
        if days_since <= cycle_length:
            animate_progress()

    root.mainloop()

if __name__ == "__main__":
    main()