import pandas as pd

def prepare_input(sample, expected_columns):
    # convert columns to one_hot encoding
    sample = pd.get_dummies(sample, columns=['cp', 'slope', 'thal'])
    
    
    for col in expected_columns:
        if col not in sample.columns:
            sample[col] = 0
    
    # sort columns
    sample = sample[expected_columns]
    
    return sample
