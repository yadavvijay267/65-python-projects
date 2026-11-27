import tkinter as tk

def miles_to_km():
    try:
        miles = float(miles_input.get())
    except ValueError:
        result_label.config(text="0")
        return
    km = miles * 1.60934
    result_label.config(text=f"{km:.2f}")

window = tk.Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

miles_input = tk.Entry(width=7)
miles_input.grid(column=1, row=0)

miles_label = tk.Label(text="Miles")
miles_label.grid(column=2, row=0)

is_equal_label = tk.Label(text="is equal to")
is_equal_label.grid(column=0, row=1)

result_label = tk.Label(text="0")
result_label.grid(column=1, row=1)

km_label = tk.Label(text="Km")
km_label.grid(column=2, row=1)

calculate_button = tk.Button(text="Calculate", command=miles_to_km)
calculate_button.grid(column=1, row=2)

if __name__ == "__main__":
    window.mainloop()
