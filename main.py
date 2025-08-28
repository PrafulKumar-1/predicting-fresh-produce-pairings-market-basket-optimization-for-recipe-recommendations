import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import matplotlib.pyplot as plt

# Generate synthetic market basket data
data = {'TransactionID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'Items': [['apple', 'banana', 'carrot'],
                  ['banana', 'orange'],
                  ['apple', 'carrot'],
                  ['banana', 'carrot'],
                  ['apple', 'orange'],
                  ['banana', 'carrot', 'grape'],
                  ['apple', 'banana'],
                  ['carrot', 'grape'],
                  ['apple', 'banana', 'orange'],
                  ['banana', 'carrot']]}
df = pd.DataFrame(data)

# Convert item lists to a one-hot encoded dataframe
def encode_units(x):
    if x <= 0:
        return 0
    if x >= 1:
        return 1

def create_basket(df):
    basket = df['Items'].str.join('|').str.get_dummies(sep='|')
    return basket

basket = create_basket(df)
basket = basket.applymap(encode_units)

# Run Apriori algorithm to find frequent itemsets
frequent_itemsets = apriori(basket, min_support=0.2, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)

# Print the association rules
print("Association Rules:")
print(rules)

# Visualize the association rules (scatter plot of support vs. confidence)
plt.figure(figsize=(10, 6))
plt.scatter(rules['support'], rules['confidence'], alpha=0.5)
plt.xlabel('Support')
plt.ylabel('Confidence')
plt.title('Association Rules: Support vs. Confidence')
plt.grid(True)
plt.show()

# Example: Recommend pairings for 'apple'
def recommend_pairings(item_name, rules, top_n=3):
    recommendations = rules[rules['antecedents'].apply(lambda x: item_name in x)]
    recommendations = recommendations.sort_values(by='lift', ascending=False).head(top_n)
    return recommendations['consequents'].tolist()

item_to_recommend = 'apple'
recommendations = recommend_pairings(item_to_recommend, rules)

print(f"\nRecommended pairings for {item_to_recommend}:")
for recommendation in recommendations:
    print(recommendation)