import numpy as np
import pandas as pd 

class DataCleaner:
    def __init__(self, numeric_fill=" mean", categorical_fill="mode", date_columns=None,z_threshold=3):
        self.numeric_fill = numeric_fill
        self.categorical_fill = categorical_fill
        self.date_columns = date_columns or []
        self.z_threshold = z_threshold
    
    def clean(self,df:pd.DataFrame)->pd.DataFrame:
        df=self.handle_missing(df)
        df=self.convert_dates(df)
        df=self.remove_outliers(df)
        return df

    def handle_missing(self,df:pd.DataFrame)->pd.DataFrame:
        for cols in df.select_dtypes(include=np.number).columns:
            if self.numeric_fill=="mean":
                df[cols].fillna(df[cols].mean(),inplace=True)
            elif self.numeric_fill=="median":
                df[cols].fillna(df[cols].median(),inplace=True)
            elif isinstance(self.numeric_fill,(int,float)):
                df[cols].fillna(self.numeric_fill,inplace=True)
            return df
        
        for cols in df.select_dtypes(include='object').columns:
            if self.categorical_fill=="mode":
                df[cols].fillna(df[cols].mode()[0],inplace=True)
            elif isinstance(self.categorical_fill,str):
                df[cols].fillna(self.categorical_fill,inplace=True)
        return df
        
    def convert_dates(self,df:pd.DataFrame)->pd.DataFrame:
        for col in self.date_columns:
            if col in df.columns:
                df[col]=pd.to_datetime(df[col],errors='coerce')
        return df

    def remove_outliers(self,df:pd.DataFrame)->pd.DataFrame:
        numeric_cols=df.select_dtypes(include=np.number).columns
        for col in numeric_cols:
            mean,std=df[col].mean(),df[col].std()
            z_score=(df[col]-mean)/std
            df=df[z_score.abs()<=self.z_threshold]
        return df

if __name__=='__main__':
   df=pd.read_csv(r'c:\Users\Abish\OneDrive\Desktop\Advance Python\day11\file.csv')
   cleaner=DataCleaner(date_columns=['Date'])
   clean_df=cleaner.clean(df)
   clean_df.to_csv(r'c:\Users\Abish\OneDrive\Desktop\Advance Python\day11\cleaned_data.csv',index=False)
   print(clean_df)








          
        