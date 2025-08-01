import pandas as pd
df=pd.read_csv("sample_energy.csv",parse_dates=['timestamp'])
print(df.head(3))
df['year']=df['timestamp'].dt.year
print(df.head(3))
df['hour']=df['timestamp'].dt.hour
print(df.tail(5))
print(df.head(20))
df_groupbyhour=df.groupby(df['timestamp'].dt.hour)['usage_kwh'].sum().reset_index()
print(df_groupbyhour)
df['date'] = df['timestamp'].dt.date
df_groupbydate = df.groupby('date')['usage_kwh'].sum().reset_index()
print(df_groupbydate)
df_groupbyday=df.groupby(df['timestamp'].dt.day)['usage_kwh'].sum().reset_index()
print(df_groupbyday)
