import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
BUFFER=40
FEATURES=['Customer','SKU','t','Demand']
def load(file):
    sheets=pd.read_excel(file,sheet_name=None)
    for d in sheets.values():
        d.columns=d.columns.astype(str).str.strip()
        if 'Month' in d: d['Month']=pd.to_datetime(d['Month'],errors='coerce').dt.to_period('M').dt.to_timestamp()
    d=sheets['Sales'].copy().rename(columns={'Qty Demand (km)':'Demand','Qty Sold':'Sold','prodouced':'Produced'})
    n=len(d)
    for c in ['Customer','SKU']: d[c]=d[c].astype('string').str.strip().replace('',pd.NA)
    for c in ['Demand','Sold']: d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d.dropna(subset=['Month','Customer','SKU','Demand','Sold']).drop_duplicates()
    d=d[(d.Demand>=0)&(d.Sold>=0)].sort_values('Month').reset_index(drop=True)
    origin=d.Month.min(); d['t']=(d.Month.dt.year-origin.year)*12+d.Month.dt.month-origin.month
    return sheets,d,origin,n-len(d)
def candidates():
    for name,est in [('Ridge',Ridge(alpha=1)),('Random Forest',RandomForestRegressor(n_estimators=200,min_samples_leaf=3,random_state=42)),('Extra Trees',ExtraTreesRegressor(n_estimators=200,min_samples_leaf=3,random_state=42))]:
        pre=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),['Customer','SKU']),('num',StandardScaler(),['t','Demand'])])
        yield name,make_pipeline(pre,est)
def train(d):
    months=sorted(d.Month.unique()); assert len(months)>=18,'At least 18 months required'
    train=d[d.Month.isin(months[:-12])]; val=d[d.Month.isin(months[-12:-6])]; test=d[d.Month.isin(months[-6:])].copy()
    scores=[]; models={}
    for name,m in candidates():
        m.fit(train[FEATURES],train.Sold); p=np.maximum(0,m.predict(val[FEATURES])); scores.append({'Model':name,'Validation MAE':mean_absolute_error(val.Sold,p)}); models[name]=m
    scores=pd.DataFrame(scores).sort_values('Validation MAE'); name=scores.iloc[0].Model; m=models[name]; pretest=d[d.Month<test.Month.min()]; m.fit(pretest[FEATURES],pretest.Sold)
    p=np.maximum(0,m.predict(test[FEATURES])); test['Predicted Sold']=np.ceil(p).astype(int); test['Recommended Production']=test['Predicted Sold']+BUFFER; test['Shortage']=np.maximum(0,test.Sold-test['Recommended Production']); test['Surplus']=np.maximum(0,test['Recommended Production']-test.Sold)
    metrics={'MAE':mean_absolute_error(test.Sold,p),'RMSE':np.sqrt(mean_squared_error(test.Sold,p)),'R2':r2_score(test.Sold,p),'Shortage rate':(test.Shortage>0).mean(),'Baseline MAE (62% demand)':mean_absolute_error(test.Sold,test.Demand*.62)}
    m.fit(d[FEATURES],d.Sold); return m,name,scores,test,metrics
def predict(m,origin,customer,sku,month,demand):
    month=pd.Timestamp(month); t=(month.year-origin.year)*12+month.month-origin.month
    p=int(np.ceil(max(0,m.predict(pd.DataFrame([[customer,sku,t,demand]],columns=FEATURES))[0])))
    return p,p+BUFFER
