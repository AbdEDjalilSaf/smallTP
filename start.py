# from tkinter import *
# from tkinter import ttk
# from re import *
# def paste_button ():
#     text = myInput.get("1.0",END)
#     myOutput.config(text=text)
    
# root = Tk()
# root.title("Programming Paradigms")
# root.geometry("700x500")
# title = Label(root , text="ALS du terme" , font ="calibri 20 bold")
# title.pack()

# myButton = ttk.Button(root , text="verify", command= paste_button)
# myButton.pack(side="bottom", ipadx=4, ipady=1,pady=60)


# myInput = Text(root ,width="30")
# myInput.pack(side="left", ipadx=40, ipady=70,padx=10)

# myOutput = Label(root ,width=30, height=50,bg="white" , anchor="nw" , justify=LEFT)
# myOutput.config(text="")
# myOutput.pack(side ="right" , ipadx=40, ipady=70,padx=10)


# root.mainloop()
















# import tkinter as tk
# from tkinter import ttk
# import re

# def paste_button(): 
#     text = myInput.get("1.0", tk.END)  
#     function = r'[a-zA-Z_]\w*' 
#     print("function",function)
#     variable = r'[a-zA-Z][a-zA-Z0-9]*'      
#     constante = r'\d+|"[^"]*"'   
#     # string = re.findall(r'"[^"]*"', text) 
#     term = rf'[a-zA-Z][a-zA-Z0-9]*\([a-zA-Z][a-zA-Z0-9]*,[0-9]*"[^"]*"\)'    
#     term = rf'{function}\({variable},{constante},{term}\)'  
#     # syntax = rf'{function}\s*\({variable},\s*{constante},\s*{term}\)'
#     syntax = rf'{function}\s*\([^)]*,\s*{constante}\s*,\s*[a-zA-Z_]\w*\s*\([^)]*,\s*\d+|"[^"]*"\s*\)\s*\)'
#     functionPrint = re.findall(function, text)
#     result = re.findall(syntax, text)
#     print("result +++++++",result)  
#     if result: 
#         myOutput.config(text="✅ Valid term\n\nLexical units:\n" + "\n".join(result) + "\n" + "function: ".join(functionPrint))
#     else:
#         myOutput.config(text="❌ Invalid term syntax")

# if __name__ == "__main__":
#     root = tk.Tk()
#     root.title("Programming Paradigms")
#     root.geometry("700x500")
#     title = tk.Label(root, text="ALS du terme", font="calibri 20 bold")
#     title.pack()

#     myButton = ttk.Button(root, text="verify", command=paste_button)
#     myButton.pack(side="bottom", ipadx=4, ipady=1, pady=60)

#     myInput = tk.Text(root, width="30")
#     myInput.pack(side="left", ipadx=40, ipady=70, padx=10)

#     myOutput = tk.Label(root, width=30, height=50, bg="white", anchor="nw", justify=tk.LEFT)
#     myOutput.config(text="")
#     myOutput.pack(side="right", ipadx=40, ipady=70, padx=10)

#     root.mainloop()
















# import tkinter as tk
# from tkinter import ttk
# import re

# class TermParser:
#     def __init__(self):
#         self.tokens = []
#         self.position = 0
#         self.lexical_units = []
    
#     def tokenize(self, text):
#         """Tokenize the input text into lexical units"""
#         token_patterns = [
#             ('IDENTIFIER', r'[a-zA-Z_]\w*'),
#             ('NUMBER', r'\d+'),
#             ('STRING', r'"[^"]*"'),
#             ('LPAREN', r'\('),
#             ('RPAREN', r'\)'),
#             ('COMMA', r','),
#             ('WHITESPACE', r'\s+'),
#         ]
        
#         tokens = []
#         text = text.strip()
#         i = 0
        
#         while i < len(text):
#             matched = False
#             for token_type, pattern in token_patterns:
#                 regex = re.compile(pattern)
#                 match = regex.match(text, i)
#                 if match:
#                     value = match.group(0)
#                     if token_type != 'WHITESPACE':
#                         tokens.append((token_type, value))
#                         self.lexical_units.append(f"{token_type}: {value}")
#                     i = match.end()
#                     matched = True
#                     break
            
#             if not matched:
#                 raise ValueError(f"Invalid character at position {i}: '{text[i]}'")
        
#         return tokens
    
#     def parse_term(self, tokens):
#         """Parse a term using stack-based approach"""
#         self.tokens = tokens
#         self.position = 0
        
#         try:
#             result = self.parse_expression()
#             if self.position < len(self.tokens):
#                 return False, "Unexpected tokens after valid term"
#             return True, result
#         except Exception as e:
#             return False, str(e)
    
#     def current_token(self):
#         """Get current token"""
#         if self.position < len(self.tokens):
#             return self.tokens[self.position]
#         return None
    
#     def consume(self, expected_type):
#         """Consume a token of expected type"""
#         token = self.current_token()
#         if token is None:
#             raise ValueError(f"Expected {expected_type} but reached end of input")
        
#         token_type, value = token
#         if token_type != expected_type:
#             raise ValueError(f"Expected {expected_type} but got {token_type}")
        
#         self.position += 1
#         return value
    
#     def parse_expression(self):
#         """Parse: Constant | Variable | Function"""
#         token = self.current_token()
        
#         if token is None:
#             raise ValueError("Unexpected end of input")
        
#         token_type, value = token
        
#         if token_type == 'NUMBER':
#             self.position += 1
#             return ('CONSTANT', value)
        
#         elif token_type == 'STRING':
#             self.position += 1
#             return ('CONSTANT', value)
        
#         elif token_type == 'IDENTIFIER':
#             self.position += 1
            
#             # Check if it's a function (has parentheses)
#             if self.current_token() and self.current_token()[0] == 'LPAREN':
#                 return self.parse_function(value)
#             else:
#                 # It's a variable
#                 return ('VARIABLE', value)
        
#         else:
#             raise ValueError(f"Unexpected token: {token_type}")
    
#     def parse_function(self, func_name):
#         """Parse function: Identifier(term1, ..., termn) where n >= 1"""
#         self.consume('LPAREN')
        
#         # Parse arguments using stack
#         args = []
#         args.append(self.parse_expression())
        
#         # Parse remaining arguments
#         while self.current_token() and self.current_token()[0] == 'COMMA':
#             self.consume('COMMA')
#             args.append(self.parse_expression())
        
#         self.consume('RPAREN')
        
#         # Check n > 1 constraint (at least 2 arguments)
#         if len(args) < 2:
#             raise ValueError(f"Function must have at least 2 arguments, got {len(args)}")
        
#         return ('FUNCTION', func_name, args)


# def verify_term():
#     """Verify the term and display results"""
#     text = input_text.get("1.0", tk.END).strip()
    
#     if not text:
#         output_label.config(text="❌ Empty input")
#         return
    
#     parser = TermParser()
    
#     try:
#         # Tokenize
#         tokens = parser.tokenize(text)
        
#         # Parse
#         success, result = parser.parse_term(tokens)
        
#         if success: 
#             output = "✅ Valid term\n\n"
#             for unit in parser.lexical_units:
#                 output += unit + "\n"
#             output_label.config(text=output)
#         else:
#             output_label.config(text=f"❌ Invalid term\n\nError: {result}")
    
#     except Exception as e:
#         output_label.config(text=f"❌ Error\n\n{str(e)}")


# # Create GUI
# if __name__ == "__main__":
#     root = tk.Tk()
#     root.title("Term Parser - Stack-Based")
#     root.geometry("900x600")
#     root.config(bg="#f0f0f0")
    
#     # Title
#     title_frame = tk.Frame(root, bg="#2c3e50", height=60)
#     title_frame.pack(fill=tk.X, pady=(0, 10))
#     title_label = tk.Label(
#         title_frame, 
#         text="ALS du terme", 
#         font=("Arial", 18, "bold"),
#         bg="#2c3e50",
#         fg="white"
#     )
#     title_label.pack(pady=15)
    
#     # Instructions
#     instructions = tk.Label(
#         root,
#         text="",
#         font=("Arial", 10),
#         bg="#f0f0f0",
#         justify=tk.LEFT
#     )
#     instructions.pack(pady=5)
    
#     # Main container
#     main_frame = tk.Frame(root, bg="#f0f0f0")
#     main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
#     # Input frame
#     input_frame = tk.Frame(main_frame, bg="#f0f0f0")
#     input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
    
#     input_label = tk.Label(input_frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
#     input_label.pack(anchor="w")
    
#     input_text = tk.Text(input_frame, width=35, height=20, font=("Courier", 11), wrap=tk.WORD)
#     input_text.pack(fill=tk.BOTH, expand=True, pady=5)
    
#     # Output frame
#     output_frame = tk.Frame(main_frame, bg="#f0f0f0")
#     output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
    
#     output_title = tk.Label(output_frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
#     output_title.pack(anchor="w")
    
#     output_label = tk.Label(
#         output_frame,
#         text="Enter a term and click 'Analyze'",
#         font=("Courier", 10),
#         bg="white",
#         relief=tk.SUNKEN,
#         anchor="nw",
#         justify=tk.LEFT,
#         padx=3,
#         pady=3
#     )
#     output_label.pack(fill=tk.BOTH, expand=True, pady=5)
    
#     # Button
#     verify_button = ttk.Button(root, text="Verify", command=verify_term)
#     verify_button.pack(pady=15, ipadx=20, ipady=5)
    
#     root.mainloop() 














import tkinter as tk
from tkinter import ttk
import re

def tokenize(text):
    """Tokenize the input text into lexical units"""
    token_patterns = [
        ('IDENTIFIER', r'[a-zA-Z_]\w*'),
        ('NUMBER', r'\d+'),
        ('STRING', r'"[^"]*"'),
        ('LPAREN', r'\('),
        ('RPAREN', r'\)'),
        ('COMMA', r','),
        ('WHITESPACE', r'\s+'),
    ]
    
    tokens = []
    lexical_units = []
    text = text.strip()
    i = 0
    
    while i < len(text):
        matched = False
        for token_type, pattern in token_patterns:
            regex = re.compile(pattern)
            match = regex.match(text, i)
            if match:
                value = match.group(0)
                if token_type != 'WHITESPACE':
                    tokens.append((token_type, value))
                    lexical_units.append(f"{token_type}: {value}")
                i = match.end()
                matched = True
                break
        
        if not matched:
            raise ValueError(f"Invalid character at position {i}: '{text[i]}'")
    
    return tokens, lexical_units

def current_token(tokens, position):
    """Get current token"""
    if position < len(tokens):
        return tokens[position]
    return None

def consume(tokens, position, expected_type):
    """Consume a token of expected type"""
    token = current_token(tokens, position)
    if token is None:
        raise ValueError(f"Expected {expected_type} but reached end of input")
    
    token_type, value = token
    if token_type != expected_type:
        raise ValueError(f"Expected {expected_type} but got {token_type}")
    
    return position + 1, value

def parse_function(tokens, position, func_name):
    """Parse function: Identifier(term1, ..., termn) where n >= 1"""
    position, _ = consume(tokens, position, 'LPAREN')
    
    # Parse arguments
    args = [] 
    position, arg = parse_expression(tokens, position)
    args.append(arg)
    
    # Parse remaining arguments
    while current_token(tokens, position) and current_token(tokens, position)[0] == 'COMMA':
        position, _ = consume(tokens, position, 'COMMA')
        position, arg = parse_expression(tokens, position)
        args.append(arg)
    
    position, _ = consume(tokens, position, 'RPAREN')
    print("args", args)
    # Check n > 1 constraint (at least 2 arguments)
    if len(args) < 2:
        raise ValueError(f"Function must have at least 2 arguments, got {len(args)}")
    
    return position, ('FUNCTION', func_name, args)

def parse_expression(tokens, position):
    """Parse: Constant | Variable | Function"""
    token = current_token(tokens, position)
    
    if token is None:
        raise ValueError("Unexpected end of input")
    
    token_type, value = token
    
    if token_type == 'NUMBER':
        position += 1
        return position, ('CONSTANT', value)
    
    elif token_type == 'STRING':
        position += 1
        return position, ('CONSTANT', value)
    
    elif token_type == 'IDENTIFIER':
        position += 1
        
        # Check if it's a function (has parentheses)
        if current_token(tokens, position) and current_token(tokens, position)[0] == 'LPAREN':
            return parse_function(tokens, position, value)
        else:
            # It's a variable
            return position, ('VARIABLE', value)
    
    else:
        raise ValueError(f"Unexpected token: {token_type}")

def parse_term(tokens):
    """Parse a term using stack-based approach"""
    position = 0
    
    try:
        position, result = parse_expression(tokens, position)
        if position < len(tokens):
            return False, "Unexpected tokens after valid term", position
        return True, result, position
    except Exception as e:
        return False, str(e), position

def verify_term():
    """Verify the term and display results"""
    text = input_text.get("1.0", tk.END).strip()
    
    if not text:
        output_label.config(text="❌ Empty input")
        return
    
    try:
        # Tokenize
        tokens, lexical_units = tokenize(text)
        
        # Parse
        success, result, _ = parse_term(tokens)
        
        if success: 
            output = "✅ Valid term\n\n"
            for unit in lexical_units:
                output += unit + "\n"
            output_label.config(text=output)
        else:
            output_label.config(text=f"❌ Invalid term\n\nError: {result}")
    
    except Exception as e:
        output_label.config(text=f"❌ Error\n\n{str(e)}")

# Create GUI
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Term Parser - Stack-Based")
    root.geometry("900x600")
    root.config(bg="#f0f0f0")
    
    # Title
    title_frame = tk.Frame(root, bg="#2c3e50", height=60)
    title_frame.pack(fill=tk.X, pady=(0, 10))
    title_label = tk.Label(
        title_frame, 
        text="ALS du terme", 
        font=("Arial", 18, "bold"),
        bg="#2c3e50",
        fg="white"
    )
    title_label.pack(pady=15)
    
    # Instructions
    instructions = tk.Label(
        root,
        text="",
        font=("Arial", 10),
        bg="#f0f0f0",
        justify=tk.LEFT
    )
    instructions.pack(pady=5)
    
    # Main container
    main_frame = tk.Frame(root, bg="#f0f0f0")
    main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    # Input frame
    input_frame = tk.Frame(main_frame, bg="#f0f0f0")
    input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
    
    input_label = tk.Label(input_frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
    input_label.pack(anchor="w")
    
    input_text = tk.Text(input_frame, width=35, height=20, font=("Courier", 11), wrap=tk.WORD)
    input_text.pack(fill=tk.BOTH, expand=True, pady=5)
    
    # Output frame
    output_frame = tk.Frame(main_frame, bg="#f0f0f0")
    output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
    
    output_title = tk.Label(output_frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
    output_title.pack(anchor="w")
    
    output_label = tk.Label(
        output_frame,
        text="Enter a term and click 'Analyze'",
        font=("Courier", 10),
        bg="white",
        relief=tk.SUNKEN,
        anchor="nw",
        justify=tk.LEFT,
        padx=3,
        pady=3
    )
    output_label.pack(fill=tk.BOTH, expand=True, pady=5)
    
    # Button
    verify_button = ttk.Button(root, text="Verify", command=verify_term)
    verify_button.pack(pady=15, ipadx=20, ipady=5)
    
    root.mainloop()





# import re
# from tkinter import *
# from tkinter import ttk, messagebox

# # --- Regex patterns ---
# CONST_PATTERN = r"(?:\d+|'[^']*')"
# VAR_PATTERN = r"[A-Za-z_]\w*"
# TERM_PATTERN = rf"(?:{CONST_PATTERN}|{VAR_PATTERN}|\s*{VAR_PATTERN}\s*\((?:[^()]*)\)\s*)"

# def analyze_term():
#     text = myInput.get("1.0", END).strip()
#     if not text:
#         messagebox.showwarning("Warning", "Please enter a term!")
#         return

#     # Check syntax
#     pattern = rf"^{TERM_PATTERN}$"
#     if re.fullmatch(pattern, text):
#         tokens = re.findall(r"\w+|'[^']*'|\d+", text)
#         myOutput.config(state='normal')
#         myOutput.delete("1.0", END)
#         myOutput.insert(END, "✅ Valid term\n\nLexical units:\n" + "\n".join(tokens))
#         myOutput.config(state='disabled')
#     else:
#         myOutput.config(state='normal')
#         myOutput.delete("1.0", END)
#         myOutput.insert(END, "❌ Invalid term syntax")
#         myOutput.config(state='disabled')

# # --- GUI setup ---
# root = Tk()
# root.title("Lexical & Syntax Analyzer - Predicate Term")
# root.geometry("700x500")

# title = Label(root, text="Analyse lexicale et syntaxique d’un terme (Paradigme Impératif)", font=("calibri", 16, "bold"))
# title.pack(pady=10)

# frame = Frame(root)
# frame.pack(pady=20)

# myInput = Text(frame, width=40, height=10)
# myInput.pack(side="left", padx=10)

# myOutput = Text(frame, width=40, height=10, bg="white", state='disabled')
# myOutput.pack(side="right", padx=10)

# verify_btn = ttk.Button(root, text="Vérifier", command=analyze_term)
# verify_btn.pack(pady=20)

# root.mainloop()
