import pandas as pd



def remove_duplicates(df, subset, output_print=False):
    
    # Identify duplicate rows
    duplicate_mask = df.duplicated(subset=subset, keep='first')
    removed_rows = df[duplicate_mask]
    trigger_rows = df[df.duplicated(subset=subset, keep=False) & ~duplicate_mask]

    # Count the number of duplicates for each trigger row
    trigger_counts = removed_rows.merge(trigger_rows, on=subset, how="left", suffixes=("_removed", "_trigger"))
    duplicate_list = trigger_counts.groupby("iteration_trigger").size().reset_index(name="duplicate_count")
    duplicate_list = list(duplicate_list.itertuples(index=False, name=None))

    # Remove duplicates from df
    df = df.drop_duplicates(subset=subset, keep='first')
    
    if output_print:
        
        width = 40
        
        #print("\n" + "=" * width + "\nRemoved Rows:\n")
        #print(removed_rows.to_string(index=False))
        #print("\n" + "=" * width + "\nTrigger Rows:\n")
        #print(trigger_rows.to_string(index=False))
        
        print("\n" + "=" * width + "\nList of Duplicate Counts:\n")
        print(duplicate_list)
    
    return df

def extract_duplicates_df(df_original, subset ):
    
    df= df_original.copy()
    # counts duplicates
    df['duplicate'] = df.groupby(subset).transform('count')

    # filtrates duplicates
    df_duplicates = df[df['duplicate'] > 1]

    # prints result
    print(df_duplicates)
    return df_duplicates
    
def ok():
    pass
        

if __name__=="__main__":

    # Create a sample DataFrame
    data = {
        'iteration': [398, 526, 6, 52, 602, 36, 54],
        'LP k handw': ['II-0', 'II-2', 'II-2', 'II-1', 'II-0', 'II-2', 'II-1'],
        'LP init': ['HU', 'II-1', 'FU', 'II-1', 'HU', 'HU', 'II-1'],
        'LP q': ['II-0', 'II-0', 'II-1', 'HU', 'II-0', 'II-0', 'II-0'],
        'LP wb': ['II-1', 'HU', 'HU', 'II-1', 'II-1', 'II-1', 'II-1'],
        'outch': [16, 16, 16, 4, 4, 4, 4],
        'inch': [32, 32, 32, 32, 32, 32, 32],
        'FREQ': [1000, 800, 400, 800, 1000, 1000, 600],
        'Latency': [20878080, 26010496, 50392832, 50820608, 78425600, 78425600, 130721456],
        'Power': [13.26, 7.685, 5.032, 6.512, 5.779, 5.779, 4.026],
        'Area': [0.0836014744, 0.0739974744, 0.0730523744, 0.0333012552, 0.0262307552, 0.0262307552, 0.0258000552]
    }

    df = pd.DataFrame(data)

    subset = ['LP init', 'LP q', 'LP wb']
    # Execute the function and modify the DataFrame
    remove_duplicates(subset, True)
