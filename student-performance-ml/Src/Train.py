import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv('../data/student_data.csv')

x=df[['G1', 'G2']]
y=df['G3']

x_train, x_test, y_train, y_test = train_test_split(x,y ,test_size= 0.2,random_state= 42)

model = LinearRegression()
model.fit(x_train, y_train)

prediction = model.predict(x_test)
from sklearn.metrics import mean_squared_error
mse=mean_squared_error(y_test, prediction)
print("MSE :",mse)