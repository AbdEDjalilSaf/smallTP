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














# import tkinter as tk
# from tkinter import ttk
# import re

# def tokenize(text):
#     """Tokenize the input text into lexical units"""
#     token_patterns = [
#         ('IDENTIFIER', r'[a-zA-Z_]\w*'),
#         ('NUMBER', r'\d+'),
#         ('STRING', r'"[^"]*"'),
#         ('LPAREN', r'\('),
#         ('RPAREN', r'\)'),
#         ('COMMA', r','),
#         ('WHITESPACE', r'\s+'),
#     ]
    
#     tokens = []
#     lexical_units = []
#     text = text.strip()
#     i = 0
    
#     while i < len(text):
#         matched = False
#         for token_type, pattern in token_patterns:
#             regex = re.compile(pattern)
#             match = regex.match(text, i)
#             if match:
#                 value = match.group(0)
#                 if token_type != 'WHITESPACE':
#                     tokens.append((token_type, value))
#                     lexical_units.append(f"{token_type}: {value}")
#                 i = match.end()
#                 matched = True
#                 break
        
#         if not matched:
#             raise ValueError(f"Invalid character at position {i}: '{text[i]}'")
    
#     return tokens, lexical_units

# def current_token(tokens, position):
#     """Get current token"""
#     if position < len(tokens):
#         return tokens[position]
#     return None

# def consume(tokens, position, expected_type):
#     """Consume a token of expected type"""
#     token = current_token(tokens, position)
#     if token is None:
#         raise ValueError(f"Expected {expected_type} but reached end of input")
    
#     token_type, value = token
#     if token_type != expected_type:
#         raise ValueError(f"Expected {expected_type} but got {token_type}")
    
#     return position + 1, value

# def parse_function(tokens, position, func_name):
#     """Parse function: Identifier(term1, ..., termn) where n >= 1"""
#     position, _ = consume(tokens, position, 'LPAREN')
    
#     # Parse arguments
#     args = [] 
#     position, arg = parse_expression(tokens, position)
#     args.append(arg)
    
#     # Parse remaining arguments
#     while current_token(tokens, position) and current_token(tokens, position)[0] == 'COMMA':
#         position, _ = consume(tokens, position, 'COMMA')
#         position, arg = parse_expression(tokens, position)
#         args.append(arg)
    
#     position, _ = consume(tokens, position, 'RPAREN')
#     print("args", args)
#     # Check n > 1 constraint (at least 2 arguments)
#     if len(args) < 2:
#         raise ValueError(f"Function must have at least 2 arguments, got {len(args)}")
    
#     return position, ('FUNCTION', func_name, args)

# def parse_expression(tokens, position):
#     """Parse: Constant | Variable | Function"""
#     token = current_token(tokens, position)
    
#     if token is None:
#         raise ValueError("Unexpected end of input")
    
#     token_type, value = token
    
#     if token_type == 'NUMBER':
#         position += 1
#         return position, ('CONSTANT', value)
    
#     elif token_type == 'STRING':
#         position += 1
#         return position, ('CONSTANT', value)
    
#     elif token_type == 'IDENTIFIER':
#         position += 1
        
#         # Check if it's a function (has parentheses)
#         if current_token(tokens, position) and current_token(tokens, position)[0] == 'LPAREN':
#             return parse_function(tokens, position, value)
#         else:
#             # It's a variable
#             return position, ('VARIABLE', value)
    
#     else:
#         raise ValueError(f"Unexpected token: {token_type}")

# def parse_term(tokens):
#     """Parse a term using stack-based approach"""
#     position = 0
    
#     try:
#         position, result = parse_expression(tokens, position)
#         if position < len(tokens):
#             return False, "Unexpected tokens after valid term", position
#         return True, result, position
#     except Exception as e:
#         return False, str(e), position

# def verify_term():
#     """Verify the term and display results"""
#     text = input_text.get("1.0", tk.END).strip()
    
#     if not text:
#         output_label.config(text="❌ Empty input")
#         return
    
#     try:
#         # Tokenize
#         tokens, lexical_units = tokenize(text)
        
#         # Parse
#         success, result, _ = parse_term(tokens)
        
#         if success: 
#             output = "✅ Valid term\n\n"
#             for unit in lexical_units:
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













# import tkinter as tk
# from tkinter import ttk
# import re
# from copy import deepcopy

# def tokenize(text):
#     """Tokenize the input text into lexical units"""
#     token_patterns = [
#         ('IDENTIFIER', r'[a-zA-Z_]\w*'),
#         ('NUMBER', r'\d+'),
#         ('STRING', r"'[^']*'"),
#         ('LPAREN', r'\('),
#         ('RPAREN', r'\)'),
#         ('COMMA', r','),
#         ('WHITESPACE', r'\s+'),
#     ]
    
#     tokens = []
#     text = text.strip()
#     i = 0
    
#     while i < len(text):
#         matched = False
#         for token_type, pattern in token_patterns:
#             regex = re.compile(pattern)
#             match = regex.match(text, i)
#             if match:
#                 value = match.group(0)
#                 if token_type != 'WHITESPACE':
#                     tokens.append((token_type, value))
#                 i = match.end()
#                 matched = True
#                 break
        
#         if not matched:
#             raise ValueError(f"Invalid character at position {i}: '{text[i]}'")
    
#     return tokens

# def current_token(tokens, position):
#     """Get current token"""
#     if position < len(tokens):
#         return tokens[position]
#     return None

# def consume(tokens, position, expected_type):
#     """Consume a token of expected type"""
#     token = current_token(tokens, position)
#     if token is None:
#         raise ValueError(f"Expected {expected_type} but reached end of input")
    
#     token_type, value = token
#     if token_type != expected_type:
#         raise ValueError(f"Expected {expected_type} but got {token_type}")
    
#     return position + 1, value

# def parse_function(tokens, position, func_name):
#     """Parse function: Identifier(term1, ..., termn) where n >= 1"""
#     position, _ = consume(tokens, position, 'LPAREN')
    
#     args = [] 
#     position, arg = parse_expression(tokens, position)
#     args.append(arg)
    
#     while current_token(tokens, position) and current_token(tokens, position)[0] == 'COMMA':
#         position, _ = consume(tokens, position, 'COMMA')
#         position, arg = parse_expression(tokens, position)
#         args.append(arg)
    
#     position, _ = consume(tokens, position, 'RPAREN')
    
#     if len(args) < 2:
#         raise ValueError(f"Function must have at least 2 arguments, got {len(args)}")
    
#     return position, ('FUNCTION', func_name, args)

# def parse_expression(tokens, position):
#     """Parse: Constant | Variable | Function"""
#     token = current_token(tokens, position)
    
#     if token is None:
#         raise ValueError("Unexpected end of input")
    
#     token_type, value = token
    
#     if token_type == 'NUMBER':
#         position += 1
#         return position, ('CONSTANT', value)
    
#     elif token_type == 'STRING':
#         position += 1
#         return position, ('CONSTANT', value)
    
#     elif token_type == 'IDENTIFIER':
#         position += 1
        
#         if current_token(tokens, position) and current_token(tokens, position)[0] == 'LPAREN':
#             return parse_function(tokens, position, value)
#         else:
#             return position, ('VARIABLE', value)
    
#     else:
#         raise ValueError(f"Unexpected token: {token_type}")

# def parse_term(text):
#     """Parse a term from text"""
#     tokens = tokenize(text)
#     position = 0
#     position, result = parse_expression(tokens, position)
#     if position < len(tokens):
#         raise ValueError("Unexpected tokens after valid term")
#     return result

# def term_to_string(term):
#     """Convert parsed term back to string representation"""
#     if term[0] == 'CONSTANT':
#         return term[1]
#     elif term[0] == 'VARIABLE':
#         return term[1]
#     elif term[0] == 'FUNCTION':
#         func_name = term[1]
#         args = ', '.join(term_to_string(arg) for arg in term[2])
#         return f"{func_name}({args})"
#     return str(term)

# def occurs_check(var, term, subst):
#     """Check if variable occurs in term (prevents infinite structures)"""
#     term = deref(term, subst)
    
#     if term[0] == 'VARIABLE':
#         return term[1] == var
#     elif term[0] == 'FUNCTION':
#         return any(occurs_check(var, arg, subst) for arg in term[2])
#     return False

# def deref(term, subst):
#     """Dereference a term using substitution"""
#     if term[0] == 'VARIABLE':
#         var_name = term[1]
#         if var_name in subst:
#             return deref(subst[var_name], subst)
#     return term

# def unify(term1, term2, subst=None):
#     """
#     Unification algorithm
#     Returns: (success, substitution, steps)
#     """
#     if subst is None:
#         subst = {}
    
#     steps = []
    
#     # Dereference both terms
#     term1 = deref(term1, subst)
#     term2 = deref(term2, subst)
    
#     steps.append(f"Unifying: {term_to_string(term1)} = {term_to_string(term2)}")
    
#     # If terms are identical
#     if term1 == term2:
#         steps.append("✓ Terms are identical")
#         return True, subst, steps
    
#     # Variable unification
#     if term1[0] == 'VARIABLE':
#         var_name = term1[1]
#         if occurs_check(var_name, term2, subst):
#             steps.append(f"✗ Occurs check failed: {var_name} occurs in {term_to_string(term2)}")
#             return False, None, steps
#         subst[var_name] = term2
#         steps.append(f"✓ Bind {var_name} = {term_to_string(term2)}")
#         return True, subst, steps
    
#     if term2[0] == 'VARIABLE':
#         var_name = term2[1]
#         if occurs_check(var_name, term1, subst):
#             steps.append(f"✗ Occurs check failed: {var_name} occurs in {term_to_string(term1)}")
#             return False, None, steps
#         subst[var_name] = term1
#         steps.append(f"✓ Bind {var_name} = {term_to_string(term1)}")
#         return True, subst, steps
    
#     # Constant unification
#     if term1[0] == 'CONSTANT' and term2[0] == 'CONSTANT':
#         if term1[1] == term2[1]:
#             steps.append("✓ Constants match")
#             return True, subst, steps
#         else:
#             steps.append(f"✗ Constants don't match: {term1[1]} ≠ {term2[1]}")
#             return False, None, steps
    
#     # Function unification
#     if term1[0] == 'FUNCTION' and term2[0] == 'FUNCTION':
#         func1_name, args1 = term1[1], term1[2]
#         func2_name, args2 = term2[1], term2[2]
        
#         if func1_name != func2_name:
#             steps.append(f"✗ Function names don't match: {func1_name} ≠ {func2_name}")
#             return False, None, steps
        
#         if len(args1) != len(args2):
#             steps.append(f"✗ Argument count mismatch: {len(args1)} ≠ {len(args2)}")
#             return False, None, steps
        
#         steps.append(f"✓ Function names match: {func1_name}")
        
#         # Unify arguments recursively
#         for i, (arg1, arg2) in enumerate(zip(args1, args2)):
#             steps.append(f"\n  Argument {i+1}:")
#             success, subst, arg_steps = unify(arg1, arg2, subst)
#             steps.extend([f"    {step}" for step in arg_steps])
#             if not success:
#                 return False, None, steps
        
#         return True, subst, steps
    
#     # Type mismatch
#     steps.append(f"✗ Type mismatch: {term1[0]} vs {term2[0]}")
#     return False, None, steps

# def perform_unification():
#     """Perform unification and display results"""
#     term1_text = input_text1.get("1.0", tk.END).strip()
#     term2_text = input_text2.get("1.0", tk.END).strip()
    
#     if not term1_text or not term2_text:
#         output_label.config(text="❌ Please enter both terms")
#         return
    
#     try:
#         # Parse both terms
#         term1 = parse_term(term1_text)
#         term2 = parse_term(term2_text)
        
#         # Perform unification
#         success, subst, steps = unify(term1, term2)
        
#         output = "=" * 50 + "\n"
#         output += "UNIFICATION PROCESS\n"
#         output += "=" * 50 + "\n\n"
        
#         output += f"Term 1: {term_to_string(term1)}\n"
#         output += f"Term 2: {term_to_string(term2)}\n\n"
        
#         output += "Steps:\n" + "-" * 50 + "\n"
#         for step in steps:
#             output += step + "\n"
        
#         output += "\n" + "=" * 50 + "\n"
        
#         if success:
#             output += "✅ UNIFICATION SUCCESSFUL\n\n"
#             if subst:
#                 output += "Substitutions:\n"
#                 for var, value in subst.items():
#                     output += f"  {var} = {term_to_string(value)}\n"
#             else:
#                 output += "No substitutions needed (terms are identical)\n"
#         else:
#             output += "❌ UNIFICATION FAILED\n"
        
#         output_label.config(text=output)
        
#     except Exception as e:
#         output_label.config(text=f"❌ Error\n\n{str(e)}")

# def clear_inputs():
#     """Clear all input and output fields"""
#     input_text1.delete("1.0", tk.END)
#     input_text2.delete("1.0", tk.END)
#     output_label.config(text="Enter two terms and click 'Unify'")

# def load_example():
#     """Load an example unification problem"""
#     input_text1.delete("1.0", tk.END)
#     input_text2.delete("1.0", tk.END)
#     input_text1.insert("1.0", "f(x, g(y, 2))")
#     input_text2.insert("1.0", "f(a, g(b, z))")

# # Create GUI
# if __name__ == "__main__":
#     root = tk.Tk()
#     root.title("Unification Algorithm - Robinson's Algorithm")
#     root.geometry("1000x700")
#     root.config(bg="#f0f0f0")
    
#     # Title
#     title_frame = tk.Frame(root, bg="#2c3e50", height=60)
#     title_frame.pack(fill=tk.X, pady=(0, 10))
#     title_label = tk.Label(
#         title_frame, 
#         text="Algorithme d'Unification", 
#         font=("Arial", 20, "bold"),
#         bg="#2c3e50",
#         fg="white"
#     )
#     title_label.pack(pady=15)
    
#     # Instructions
#     # instructions = tk.Label(
#     #     root,
#     #     text="Enter two terms to unify. Example: f(x, y) and f(a, b)\n" +
#     #          "Syntax: Variables (x, y), Constants (1, 'abc'), Functions f(term1, term2, ...)",
#     #     font=("Arial", 10),
#     #     bg="#f0f0f0",
#     #     justify=tk.CENTER
#     # )
#     # instructions.pack(pady=5)
    
#     # Input container
#     input_container = tk.Frame(root, bg="#f0f0f0")
#     input_container.pack(fill=tk.X, padx=20, pady=10)
    
#     # Term 1 frame
#     term1_frame = tk.Frame(input_container, bg="#f0f0f0")
#     term1_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
    
#     input_label1 = tk.Label(term1_frame, text="Term 1:", font=("Arial", 12, "bold"), bg="#f0f0f0")
#     input_label1.pack(anchor="w")
    
#     input_text1 = tk.Text(term1_frame, width=35, height=4, font=("Courier", 11), wrap=tk.WORD)
#     input_text1.pack(fill=tk.BOTH, expand=True, pady=5)
    
#     # Term 2 frame
#     term2_frame = tk.Frame(input_container, bg="#f0f0f0")
#     term2_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
    
#     input_label2 = tk.Label(term2_frame, text="Term 2:", font=("Arial", 12, "bold"), bg="#f0f0f0")
#     input_label2.pack(anchor="w")
    
#     input_text2 = tk.Text(term2_frame, width=35, height=4, font=("Courier", 11), wrap=tk.WORD)
#     input_text2.pack(fill=tk.BOTH, expand=True, pady=5)
    
#     # Buttons frame
#     button_frame = tk.Frame(root, bg="#f0f0f0")
#     button_frame.pack(pady=10)
    
#     unify_button = ttk.Button(button_frame, text="Unify", command=perform_unification)
#     unify_button.pack(side=tk.LEFT, padx=5, ipadx=20, ipady=5)
    
#     # example_button = ttk.Button(button_frame, text="Load Example", command=load_example)
#     # example_button.pack(side=tk.LEFT, padx=5, ipadx=15, ipady=5)
    
#     clear_button = ttk.Button(button_frame, text="Clear", command=clear_inputs)
#     clear_button.pack(side=tk.LEFT, padx=5, ipadx=20, ipady=5)
    
#     # Output frame
#     output_frame = tk.Frame(root, bg="#f0f0f0")
#     output_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
#     output_title = tk.Label(output_frame, text="Result:", font=("Arial", 12, "bold"), bg="#f0f0f0")
#     output_title.pack(anchor="w")
    
#     # Scrollbar for output
#     output_scroll_frame = tk.Frame(output_frame)
#     output_scroll_frame.pack(fill=tk.BOTH, expand=True)
    
#     scrollbar = tk.Scrollbar(output_scroll_frame)
#     scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
#     output_label = tk.Text(
#         output_scroll_frame,
#         font=("Courier", 10),
#         bg="white",
#         relief=tk.SUNKEN,
#         wrap=tk.WORD,
#         yscrollcommand=scrollbar.set,
#         state=tk.NORMAL
#     )
#     output_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
#     scrollbar.config(command=output_label.yview)
    
#     # Make output read-only by binding keys
#     output_label.insert("1.0", "Enter two terms and click 'Unify'")
#     output_label.config(state=tk.DISABLED)
    
#     # Override config to handle text updates
#     original_config = output_label.config
#     def new_config(**kwargs):
#         if 'text' in kwargs:
#             output_label.config(state=tk.NORMAL)
#             output_label.delete("1.0", tk.END)
#             output_label.insert("1.0", kwargs['text'])
#             output_label.config(state=tk.DISABLED)
#             del kwargs['text']
#         if kwargs:
#             original_config(**kwargs)
#     output_label.config = new_config
    
#     root.mainloop()








import tkinter as tk
from tkinter import ttk
import re
from copy import deepcopy

def tokenize(text):
    """Tokenize the input text into lexical units"""
    token_patterns = [
        ('IDENTIFIER', r'[a-zA-Z_]\w*'),
        ('NUMBER', r'\d+'),
        ('STRING', r"'[^']*'"),
        ('LPAREN', r'\('),
        ('RPAREN', r'\)'),
        ('COMMA', r','),
        ('WHITESPACE', r'\s+'),
    ]
    
    tokens = []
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
                i = match.end()
                matched = True
                break
        
        if not matched:
            raise ValueError(f"Invalid character at position {i}: '{text[i]}'")
    
    return tokens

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
    
    args = [] 
    position, arg = parse_expression(tokens, position)
    args.append(arg)
    
    while current_token(tokens, position) and current_token(tokens, position)[0] == 'COMMA':
        position, _ = consume(tokens, position, 'COMMA')
        position, arg = parse_expression(tokens, position)
        args.append(arg)
    
    position, _ = consume(tokens, position, 'RPAREN')
    
    # Changed: Allow functions with 1 or more arguments
    if len(args) < 1:
        raise ValueError(f"Function must have at least 1 argument, got {len(args)}")
    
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
        
        if current_token(tokens, position) and current_token(tokens, position)[0] == 'LPAREN':
            return parse_function(tokens, position, value)
        else:
            return position, ('VARIABLE', value)
    
    else:
        raise ValueError(f"Unexpected token: {token_type}")

def parse_term(text):
    """Parse a term from text"""
    tokens = tokenize(text)
    position = 0
    position, result = parse_expression(tokens, position)
    if position < len(tokens):
        raise ValueError("Unexpected tokens after valid term")
    return result

def term_to_string(term):
    """Convert parsed term back to string representation"""
    if term[0] == 'CONSTANT':
        return term[1]
    elif term[0] == 'VARIABLE':
        return term[1]
    elif term[0] == 'FUNCTION':
        func_name = term[1]
        args = ', '.join(term_to_string(arg) for arg in term[2])
        return f"{func_name}({args})"
    return str(term)

def occurs_check(var, term, subst):
    """Check if variable occurs in term (prevents infinite structures)"""
    term = deref(term, subst)
    
    if term[0] == 'VARIABLE':
        return term[1] == var
    elif term[0] == 'FUNCTION':
        return any(occurs_check(var, arg, subst) for arg in term[2])
    return False

def deref(term, subst):
    """Dereference a term using substitution"""
    if term[0] == 'VARIABLE':
        var_name = term[1]
        if var_name in subst:
            return deref(subst[var_name], subst)
    return term

def unify(term1, term2, subst=None):
    """
    Unification algorithm
    Returns: (success, substitution, steps)
    """
    if subst is None:
        subst = {}
    
    steps = []
    
    # Dereference both terms
    term1 = deref(term1, subst)
    term2 = deref(term2, subst)
    
    steps.append(f"Unifying: {term_to_string(term1)} = {term_to_string(term2)}")
    
    # If terms are identical
    if term1 == term2:
        steps.append("✓ Terms are identical")
        return True, subst, steps
    
    # Variable unification
    if term1[0] == 'VARIABLE':
        var_name = term1[1]
        if occurs_check(var_name, term2, subst):
            steps.append(f"✗ Occurs check failed: {var_name} occurs in {term_to_string(term2)}")
            return False, None, steps
        subst[var_name] = term2
        steps.append(f"✓ Bind {var_name} = {term_to_string(term2)}")
        return True, subst, steps
    
    if term2[0] == 'VARIABLE':
        var_name = term2[1]
        if occurs_check(var_name, term1, subst):
            steps.append(f"✗ Occurs check failed: {var_name} occurs in {term_to_string(term1)}")
            return False, None, steps
        subst[var_name] = term1
        steps.append(f"✓ Bind {var_name} = {term_to_string(term1)}")
        return True, subst, steps
    
    # Constant unification
    if term1[0] == 'CONSTANT' and term2[0] == 'CONSTANT':
        if term1[1] == term2[1]:
            steps.append("✓ Constants match")
            return True, subst, steps
        else:
            steps.append(f"✗ Constants don't match: {term1[1]} ≠ {term2[1]}")
            return False, None, steps
    
    # Function unification
    if term1[0] == 'FUNCTION' and term2[0] == 'FUNCTION':
        func1_name, args1 = term1[1], term1[2]
        func2_name, args2 = term2[1], term2[2]
        
        if func1_name != func2_name:
            steps.append(f"✗ Function names don't match: {func1_name} ≠ {func2_name}")
            return False, None, steps
        
        if len(args1) != len(args2):
            steps.append(f"✗ Argument count mismatch: {len(args1)} ≠ {len(args2)}")
            return False, None, steps
        
        steps.append(f"✓ Function names match: {func1_name}")
        
        # Unify arguments recursively
        for i, (arg1, arg2) in enumerate(zip(args1, args2)):
            steps.append(f"\n  Argument {i+1}:")
            success, subst, arg_steps = unify(arg1, arg2, subst)
            steps.extend([f"    {step}" for step in arg_steps])
            if not success:
                return False, None, steps
        
        return True, subst, steps
    
    # Type mismatch
    steps.append(f"✗ Type mismatch: {term1[0]} vs {term2[0]}")
    return False, None, steps

def perform_unification():
    """Perform unification and display results"""
    term1_text = input_text1.get("1.0", tk.END).strip()
    term2_text = input_text2.get("1.0", tk.END).strip()
    
    if not term1_text or not term2_text:
        output_label.config(text="❌ Please enter both terms")
        return
    
    try:
        # Parse both terms
        term1 = parse_term(term1_text)
        term2 = parse_term(term2_text)
        
        # Perform unification
        success, subst, steps = unify(term1, term2)
        
        output = "=" * 50 + "\n"
        output += "UNIFICATION PROCESS\n"
        output += "=" * 50 + "\n\n"
        
        output += f"Term 1: {term_to_string(term1)}\n"
        output += f"Term 2: {term_to_string(term2)}\n\n"
        
        output += "Steps:\n" + "-" * 50 + "\n"
        for step in steps:
            output += step + "\n"
        
        output += "\n" + "=" * 50 + "\n"
        
        if success:
            output += "✅ UNIFICATION SUCCESSFUL\n\n"
            if subst:
                output += "Substitutions:\n"
                for var, value in subst.items():
                    output += f"  {var} = {term_to_string(value)}\n"
            else:
                output += "No substitutions needed (terms are identical)\n"
        else:
            output += "❌ UNIFICATION FAILED\n"
        
        output_label.config(text=output)
        
    except Exception as e:
        output_label.config(text=f"❌ Error\n\n{str(e)}")

def clear_inputs():
    """Clear all input and output fields"""
    input_text1.delete("1.0", tk.END)
    input_text2.delete("1.0", tk.END)
    output_label.config(text="Enter two terms and click 'Unify'")

def load_example(num):
    """Load example unification problems"""
    examples = [
        ("f(g(x), y, k(x))", "f(y, h(z), k(y))"),
        ("g(h(x, z), z)", "g(z, h(f(6), 5))"),
        ("f(f, h(x))", "f(g(2), z)"),
        ("f(x, h(x))", "f(g(2), y)"),
        ("g(h(x, 5), z)", "g(z, h(f(u), 5))"),
        ("f(x, g(h(z), x), y)", "f(k(z), y, g(h(j(u)), x))"),
        ("f(x, g(h(z), x), y)", "f(k(z), y, g(u, z))"),
        ("g(h(x), y)", "g(h(f(y)), z)")
    ]
    
    if 0 <= num < len(examples):
        input_text1.delete("1.0", tk.END)
        input_text2.delete("1.0", tk.END)
        input_text1.insert("1.0", examples[num][0])
        input_text2.insert("1.0", examples[num][1])

# Create GUI
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Unification Algorithm - Robinson's Algorithm")
    root.geometry("1000x700")
    root.config(bg="#f0f0f0")
    
    # Title
    title_frame = tk.Frame(root, bg="#2c3e50", height=60)
    title_frame.pack(fill=tk.X, pady=(0, 10))
    title_label = tk.Label(
        title_frame, 
        text="Algorithme d'Unification", 
        font=("Arial", 20, "bold"),
        bg="#2c3e50",
        fg="white"
    )
    title_label.pack(pady=15)
    
    # Input container
    input_container = tk.Frame(root, bg="#f0f0f0")
    input_container.pack(fill=tk.X, padx=20, pady=10)
    
    # Term 1 frame
    term1_frame = tk.Frame(input_container, bg="#f0f0f0")
    term1_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
    
    input_label1 = tk.Label(term1_frame, text="Term 1:", font=("Arial", 12, "bold"), bg="#f0f0f0")
    input_label1.pack(anchor="w")
    
    input_text1 = tk.Text(term1_frame, width=35, height=4, font=("Courier", 11), wrap=tk.WORD)
    input_text1.pack(fill=tk.BOTH, expand=True, pady=5)
    
    # Term 2 frame
    term2_frame = tk.Frame(input_container, bg="#f0f0f0")
    term2_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
    
    input_label2 = tk.Label(term2_frame, text="Term 2:", font=("Arial", 12, "bold"), bg="#f0f0f0")
    input_label2.pack(anchor="w")
    
    input_text2 = tk.Text(term2_frame, width=35, height=4, font=("Courier", 11), wrap=tk.WORD)
    input_text2.pack(fill=tk.BOTH, expand=True, pady=5)
    
    # Buttons frame
    button_frame = tk.Frame(root, bg="#f0f0f0")
    button_frame.pack(pady=10)
    
    unify_button = ttk.Button(button_frame, text="Unify", command=perform_unification)
    unify_button.pack(side=tk.LEFT, padx=5, ipadx=20, ipady=5)
    
    clear_button = ttk.Button(button_frame, text="Clear", command=clear_inputs)
    clear_button.pack(side=tk.LEFT, padx=5, ipadx=20, ipady=5)
    
    # Examples frame
    examples_frame = tk.Frame(root, bg="#f0f0f0")
    examples_frame.pack(pady=5)
    
    examples_label = tk.Label(examples_frame, text="Load Example:", font=("Arial", 10, "bold"), bg="#f0f0f0")
    examples_label.pack(side=tk.LEFT, padx=5)
    
    for i in range(1, 9):
        btn = ttk.Button(examples_frame, text=str(i), command=lambda n=i-1: load_example(n), width=3)
        btn.pack(side=tk.LEFT, padx=2)
    
    # Output frame
    output_frame = tk.Frame(root, bg="#f0f0f0")
    output_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    output_title = tk.Label(output_frame, text="Result:", font=("Arial", 12, "bold"), bg="#f0f0f0")
    output_title.pack(anchor="w")
    
    # Scrollbar for output
    output_scroll_frame = tk.Frame(output_frame)
    output_scroll_frame.pack(fill=tk.BOTH, expand=True)
    
    scrollbar = tk.Scrollbar(output_scroll_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    output_label = tk.Text(
        output_scroll_frame,
        font=("Courier", 10),
        bg="white",
        relief=tk.SUNKEN,
        wrap=tk.WORD,
        yscrollcommand=scrollbar.set,
        state=tk.NORMAL
    )
    output_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=output_label.yview)
    
    # Make output read-only by binding keys
    output_label.insert("1.0", "Enter two terms and click 'Unify'")
    output_label.config(state=tk.DISABLED)
    
    # Override config to handle text updates
    original_config = output_label.config
    def new_config(**kwargs):
        if 'text' in kwargs:
            output_label.config(state=tk.NORMAL)
            output_label.delete("1.0", tk.END)
            output_label.insert("1.0", kwargs['text'])
            output_label.config(state=tk.DISABLED)
            del kwargs['text']
        if kwargs:
            original_config(**kwargs)
    output_label.config = new_config
    
    root.mainloop()