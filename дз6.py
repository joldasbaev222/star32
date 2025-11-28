def capitalize_fourth(s):
    if len(s) < 4:
        return s  
    return s[:3] + s[3].upper() + s[4:]
print(capitalize_fourth("makdonald"))  
