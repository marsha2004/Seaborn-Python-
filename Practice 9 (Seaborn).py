import seaborn as sns
import matplotlib.pyplot as plt
df=sns.load_dataset('tips')
print(df.head())
'''
# Heatmap
filter=df[['total_bill','tip','size']]
print(filter.corr())
sns.heatmap(filter.corr())
plt.show()


# Jointplot
sns.jointplot(x='tip',y='total_bill',data=df,kind='hex')
plt.show()

# Pairplot
sns.pairplot(data=df,hue='sex')
plt.show()


# Countplot
sns.countplot(x="sex",data=df)
plt.show()
sns.countplot(y="smoker",data=df)
plt.show()
'''
# Barplot
sns.barplot(x='sex',y='total_bill',data=df)
plt.show()