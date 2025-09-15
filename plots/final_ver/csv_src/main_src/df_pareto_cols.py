

from .pareto_utility import is_dominated, is_dominated_2d

def pareto_3d(df, index1, index2, index3):
    # Extract columns as lists
    col1 = df[index1].tolist()
    col2 = df[index2].tolist()
    col3 = df[index3].tolist()
    
    # Combine columns into a list of points
    points = list(zip(col1, col2, col3))
    
    # Create the new column 'pareto_A_P_L' by applying the 'is_dominated' function
    df['pareto_A_P_L'] = [not is_dominated(point, points) for point in points]    
    return 'pareto_A_P_L'
    
def pareto_2d(df, index1, index2):
    # Extract columns as lists
    col1 = df[index1].tolist()
    col2 = df[index2].tolist()
    
    # Combine columns into a list of points
    points = list(zip(col1, col2))
    
    # Create the new column with a name based on the indices
    col_name = f"pareto_{index1}_{index2}"
    
    # Apply the 'is_dominated_2d' function to create the new column
    df[col_name] = [not is_dominated_2d(point, points, 0, 1) for point in points] 
    return col_name