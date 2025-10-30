#       Visualization Libraries
# Matplotlib
# Pandas
# Seabon
# Altair
# Plotly, Plotly Express


#Basic Scatter Plots with Matplotlib
import matplotlib.pylot as plt
plt.plot(data.sepal_lenght,
         data.sepal_width,
         marker='o',)


#Statistical Plotting with Seaborn
sns.pairplot(data, hue='species', size=3)


#Histograms with Matplotlib
pit.hist(data.sepal_lenght, bins=25)


# Настройка Matplotli Plots
fig, ax = plt.subplots()
ax.barh(np.arrange(10),
        data.sepal_width.iloc[:10])

ax.set_ytricks(np.arange(0.4,10.4,1.0))
ax.set_ytrickables(np.arange(1,11))
ax.set(xlabel='xlabel', ylabel='ylabel', title= 'Title')


#Incorporating Statistical Calculations
(data
 .groupy('species')
 .mean()
 .plot(color=['red', 'green', 'blue'],
       fontsize=10.0, figsize=(10,10)))


# Altair in Python: Data Visualizations
alt.Chart(movies_2000).mark_
point().encode(
    alt.X('Production'),
    alt.Y('Worldwide'),
    alt.Size('Popularity'),
    alt.Color('Species'),
    alt.OpacityValue(0.7), toolip=
    [alt.Toolip("Title")]). interactive()

