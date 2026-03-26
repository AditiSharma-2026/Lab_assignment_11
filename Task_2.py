import pandas as pd

# Create DataFrame
data = {
    'State': ['Maharashtra', 'Gujarat', 'Rajasthan', 'Karnataka', 'Tamil Nadu'],
    'Area': [307713, 196244, 342239, 191791, 130058],  # in sq km
    'Population': [124000000, 70000000, 81000000, 68000000, 78000000]
}

df = pd.DataFrame(data)

# a) Complete information
print("\n--- State Information ---")
print(df)

# b) State with largest area
largest_area = df[df['Area'] == df['Area'].max()]
print("\nState with Largest Area:")
print(largest_area['State'].values[0])

# c) State with largest population
largest_pop = df[df['Population'] == df['Population'].max()]
print("\nState with Largest Population:")
print(largest_pop['State'].values[0])

# d) Population Density
df['Density'] = df['Population'] / df['Area']

print("\n--- Population Density ---")
print(df[['State', 'Density']])

# e) State with highest population density
highest_density = df[df['Density'] == df['Density'].max()]
print("\nState with Highest Population Density:")
print(highest_density['State'].values[0])