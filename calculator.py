import tkinter as tk
from tkinter import ttk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Variables
        self.current = ""
        self.result = ""
        self.operation = None
        self.new_num = True
        
        # Configure style
        self.root.configure(bg='#1e1e1e')
        
        # Create display
        self.create_display()
        
        # Create buttons
        self.create_buttons()
        
        # Bind keyboard events
        self.bind_keys()
    
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg='#1e1e1e')
        display_frame.pack(expand=True, fill="both", padx=10, pady=(20, 10))
        
        # Expression display (shows the calculation)
        self.expression_label = tk.Label(
            display_frame,
            text="",
            font=("Arial", 14),
            bg='#1e1e1e',
            fg='#888',
            anchor='e'
        )
        self.expression_label.pack(expand=True, fill='both')
        
        # Main display
        self.display = tk.Entry(
            display_frame,
            font=("Arial", 32, "bold"),
            bg='#2e2e2e',
            fg='white',
            bd=0,
            justify='right',
            insertbackground='white'
        )
        self.display.pack(expand=True, fill='both', ipady=10)
        self.display.insert(0, "0")
        
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg='#1e1e1e')
        button_frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))
        
        # Button configuration
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        # Scientific functions row
        sci_buttons = ['sin', 'cos', 'tan', '√', 'x²', 'log']
        sci_frame = tk.Frame(button_frame, bg='#1e1e1e')
        sci_frame.grid(row=0, column=0, columnspan=4, pady=5)
        
        for i, btn in enumerate(sci_buttons):
            self.create_button(
                sci_frame, btn, 
                row=0, col=i,
                width=6, height=1,
                bg='#3a3a3a',
                command=lambda x=btn: self.scientific_operation(x)
            )
        
        # Main calculator buttons
        for i, row in enumerate(buttons, start=1):
            for j, btn_text in enumerate(row):
                if btn_text == '0':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j, columnspan=2,
                        command=lambda x=btn_text: self.number_press(x)
                    )
                elif btn_text == '=':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j+1, columnspan=2,
                        bg='#4CAF50',
                        command=self.calculate
                    )
                elif btn_text in '0123456789':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        command=lambda x=btn_text: self.number_press(x)
                    )
                elif btn_text == '.':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        command=lambda: self.decimal_press()
                    )
                elif btn_text == 'C':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        bg='#f44336',
                        command=self.clear
                    )
                elif btn_text == '±':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        bg='#555',
                        command=self.negate
                    )
                elif btn_text == '%':
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        bg='#555',
                        command=self.percentage
                    )
                else:
                    self.create_button(
                        button_frame, btn_text,
                        row=i, col=j,
                        bg='#FF9800',
                        command=lambda x=btn_text: self.operation_press(x)
                    )
    
    def create_button(self, parent, text, row, col, columnspan=1, width=10, height=2, bg='#333', command=None):
        btn = tk.Button(
            parent,
            text=text,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg='white',
            bd=0,
            width=width,
            height=height,
            command=command,
            activebackground='#555',
            activeforeground='white'
        )
        btn.grid(row=row, column=col, columnspan=columnspan, padx=2, pady=2, sticky="nsew")
        
        # Configure grid weights
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        # Hover effect
        btn.bind("<Enter>", lambda e: btn.config(bg=self.lighten_color(bg)))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg))
        
        return btn
    
    def lighten_color(self, color):
        # Simple color lightening for hover effect
        colors = {
            '#333': '#444',
            '#FF9800': '#FFB74D',
            '#4CAF50': '#66BB6A',
            '#f44336': '#ef5350',
            '#555': '#666',
            '#3a3a3a': '#4a4a4a'
        }
        return colors.get(color, '#555')
    
    def number_press(self, num):
        if self.new_num:
            self.display.delete(0, tk.END)
            self.new_num = False
        
        current = self.display.get()
        if current == "0":
            self.display.delete(0, tk.END)
        
        self.display.insert(tk.END, num)
    
    def decimal_press(self):
        current = self.display.get()
        if '.' not in current:
            if self.new_num:
                self.display.delete(0, tk.END)
                self.display.insert(0, "0.")
                self.new_num = False
            else:
                self.display.insert(tk.END, '.')
    
    def operation_press(self, op):
        if self.current and not self.new_num:
            self.calculate()
        
        self.current = self.display.get()
        self.operation = op
        self.new_num = True
        
        # Update expression label
        op_symbols = {'÷': '/', '×': '*', '−': '-', '+': '+'}
        self.expression_label.config(text=f"{self.current} {op}")
    
    def calculate(self):
        if not self.operation or not self.current:
            return
        
        try:
            second = float(self.display.get())
            first = float(self.current)
            
            if self.operation == '÷':
                if second == 0:
                    result = "Error: Division by zero"
                else:
                    result = first / second
            elif self.operation == '×':
                result = first * second
            elif self.operation == '−':
                result = first - second
            elif self.operation == '+':
                result = first + second
            
            # Format result
            if isinstance(result, (int, float)):
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            
            # Clear expression label
            self.expression_label.config(text="")
            
            self.current = ""
            self.operation = None
            self.new_num = True
            
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
            self.new_num = True
    
    def scientific_operation(self, op):
        try:
            value = float(self.display.get())
            
            if op == 'sin':
                result = math.sin(math.radians(value))
            elif op == 'cos':
                result = math.cos(math.radians(value))
            elif op == 'tan':
                result = math.tan(math.radians(value))
            elif op == '√':
                if value < 0:
                    result = "Error: Invalid input"
                else:
                    result = math.sqrt(value)
            elif op == 'x²':
                result = value ** 2
            elif op == 'log':
                if value <= 0:
                    result = "Error: Invalid input"
                else:
                    result = math.log10(value)
            
            # Format result
            if isinstance(result, (int, float)):
                if abs(result) < 1e-10:
                    result = 0
                elif result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.new_num = True
            
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
            self.new_num = True
    
    def clear(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
        self.current = ""
        self.operation = None
        self.new_num = True
        self.expression_label.config(text="")
    
    def negate(self):
        try:
            value = float(self.display.get())
            value = -value
            
            if value == int(value):
                value = int(value)
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(value))
            
        except:
            pass
    
    def percentage(self):
        try:
            value = float(self.display.get())
            value = value / 100
            
            self.display.delete(0, tk.END)
            self.display.insert(0, str(value))
            self.new_num = True
            
        except:
            pass
    
    def bind_keys(self):
        # Number keys
        for i in range(10):
            self.root.bind(str(i), lambda e, x=str(i): self.number_press(x))
        
        # Operation keys
        self.root.bind('+', lambda e: self.operation_press('+'))
        self.root.bind('-', lambda e: self.operation_press('−'))
        self.root.bind('*', lambda e: self.operation_press('×'))
        self.root.bind('/', lambda e: self.operation_press('÷'))
        
        # Other keys
        self.root.bind('.', lambda e: self.decimal_press())
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('=', lambda e: self.calculate())
        self.root.bind('<Escape>', lambda e: self.clear())
        self.root.bind('c', lambda e: self.clear())
        self.root.bind('C', lambda e: self.clear())
        
        # Backspace
        self.root.bind('<BackSpace>', self.backspace)
    
    def backspace(self, event):
        current = self.display.get()
        if len(current) > 1:
            self.display.delete(len(current)-1, tk.END)
        else:
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
            self.new_num = True


def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()