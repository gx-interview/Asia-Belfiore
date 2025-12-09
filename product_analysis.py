import pandas as pd # pandas>=2.1.1

def get_product_total(df):
    """
    Calculates the total spent for each product based on the following:
    -   Product A is an outright and, if product purity is 'Pure', the 
        total should therefore be calculated as amount * price
    -   Product B is a diff and the total should be found by taking its 
        respective Product A price (the one with matching timestamp) from
        the price of Product B given, before multiplying by the amount
        of Product B
    -   If the Product purity is 'Impure' prices should be reduced to 3/4 
        of its given value when calculating the total 
    
    Args:
        df: Dataframe of the loaded 'source.csv' file

    Returns:
        dict: calculated total for each product in the Dataframe (by index)
    """
    # store total of each product based on its dataframe index
    dataframe_total = {i:0 for i in range(len(df))}
    
    # iterate through all products (rows) in Dataframe
    for index, product in df.iterrows():
        # extract product value based on the type (A or B)
        if product['Name'] == 'ProductA':
            price = product['Price']
        else:
            # find respective ProductA price by matching timestamp
            respective_product = df[(df['Name']=='ProductA') & (df['Datetime']==product['Datetime'])]
            price = product['Price'] - respective_product['Price'].item()
        
        # reduce value by 25% if product is impure
        if product['Purity'] == 'Impure':
            price = price * 0.75

        # store total of each product by index
        dataframe_total[index] = product['Amount'] * price

    return dataframe_total

def main():
    """
    Main function that:
    -   Loads data from the csv 'source.csv' file
    -   Converts timestamps from timezone UTC to UTC+6
    -   Adds a new 'Total' column which holds the total value
        NB: name of coulmn added as 'Total' to keep the same style
        as the rest of the Dataframe Columns (Capitalized)
    -   Saves the results to a cvs file 'result.csv'
    """
    # Load csv data from 'source.csv' file
    source_data = pd.read_csv('source.csv')
    print("Loaded file 'source.csv' as Dataframe.")
    # Convert values in datetime column from timezone UTC to UTC+6
    source_data['Datetime'] = pd.to_datetime(source_data['Datetime'], utc=True)
    source_data['Datetime'] = source_data['Datetime'].dt.tz_convert('Asia/Bishkek') # UTC+6
    print("Timestamp values converted from UTC to UTC+6")
    # Add new 'total' column:
    source_data['Total'] = get_product_total(source_data)
    print("Added 'Total' column.")
    # Save the result to the new file 'result.csv'
    source_data.set_index('Name').to_csv('result.csv')
    # print(source_data.head())
    print("Saved results to 'result.csv'")

if __name__ == '__main__':
    main()