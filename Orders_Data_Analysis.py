#!/usr/bin/env python
# coding: utf-8

# In[52]:


#import Libraries
#!pip install kaggle
import kaggle
get_ipython().system('kaggle datasets download ankitbansal06/retail-orders -f orders.csv')


# In[53]:


# extract file form zip file
import zipfile
zip_ref = zipfile.ZipFile('orders.csv.zip') 
zip_ref.extractall() # extract file to dir
zip_ref.close() # close file


# In[54]:


#read data from the file and handle null values
import pandas as pd
df = pd.read_csv('orders.csv')

df = pd.read_csv('orders.csv',na_values=['Not Available','unknown'])
df['Ship Mode'].unique()

df.head(20)


# In[55]:


#rename columns names ,,make them in lower case and replace spaces with underscore
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df.head(5)


# In[56]:


#derive new columns discount, sales price and profit
df['discount'] = df['list_price']*df['discount_percent']*.01
df['sales_price'] = df['list_price'] - df['discount']
df['profit'] = df['sales_price'] - df['cost_price']


# In[57]:


#convert order date from object data type to datetime

df['order_date']=pd.to_datetime(df['order_date'],format="%Y-%m-%d")
df.dtypes


# In[58]:


#drop cost price list price and discount percent columns
df.drop(columns=['list_price', 'cost_price', 'discount_percent'],inplace=True)


# In[59]:


#load the data into sql server using replace option

import sqlalchemy as sal

engine = sal.create_engine(
    "mssql+pyodbc://Smit\\SQLEXPRESS/master"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&TrustServerCertificate=yes")

conn = engine.connect()


# In[60]:


#load the data into sql server using append option
df.to_sql('df_orders', con=conn , index=False, if_exists = 'append')


# In[ ]:




