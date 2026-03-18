import pandas as pd
import numpy as np

df= pd.read_csv('./ventas.csv')

# print(df.head())

df['total_venta']=df['cantidad']*df['precio_unitario']
# print(df)
agrupacion_df=df.groupby('region').agg(
  total_ventas=('total_venta', 'sum'),
  tickets =('cantidad','mean')
)

print(agrupacion_df)
agrupacion_df.to_csv('datos.csv', index=False)

