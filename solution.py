import pandas
def add_virtual_column(df:pandas.DataFrame, role:str, new_column: str) -> pandas.DataFrame:
    # Validate column names - only letters and underscores
    for col in df.columns:
        if not col.replace("_","").isalpha():
            return pandas.DataFrame
    
    # Extract potential column names from the expression
    tokens =[]
    current_token = []
    for char in role:
        if char.isalpha() or char == '_':
            current_token.append(char)
        else:
            if current_token:
                tokens.append(''.join(current_token))
                current_token = []
    if current_token:
        tokens.append(''.join(current_token))
    
    # Check if all potential columns from the expression exist in the DataFrame
    for token in tokens:
        if token not in df.columns:
            return pandas.DataFrame()
    
    # Check if the expression contains only allowed characters
    allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_+-*/ "
    if not all(char in allowed_chars for char in role):
        return pandas.DataFrame()
    if not all(char in allowed_chars[:-5] for char in new_column):
        return pandas.DataFrame()

    try:
        # Copy the DataFrame to avoid modifying the original
        df_copy=df.copy()
        # Calculate the value of the new column
        df_copy[new_column]=df_copy.eval(role)
        return df_copy
    except:
        return pandas.DataFrame()