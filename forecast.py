import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split 
def loaddata(path="sample_energy.csv"):
    df=pd.read_csv(path,parse_dates=['timestamp'])
    df['hour']=df['timestamp'].dt.hour
    df['day']=df['timestamp'].dt.day_name()
    return df

def train_forecast_model(df): #training the model ,passing the data to function as df
    df_gropued=df.groupby(df['hour'])['usage_kwh'].sum().reset_index()
    x=df_gropued[['hour']] # prints column name with dtaa using [[]]
    y=df_gropued['usage_kwh'] #column wiyhout name using only []
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
    model=LinearRegression()
    model.fit(x_train,y_train)
    return model

def predict_usage(model,hrs):
    return model.predict(pd.array(hrs).reshape(-1,1))
