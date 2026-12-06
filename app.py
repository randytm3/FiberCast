import json, math
from pathlib import Path
from datetime import date
import streamlit as st
import pandas as pd
st.set_page_config(page_title='FiberCast | MEFC',page_icon='📊',layout='wide')
f=json.loads(Path(__file__).with_name('forecast.json').read_text())
st.markdown('''<style>[data-testid="stMetric"]{border:1px solid #d4dce5;border-radius:12px;padding:18px} h1{color:#e58a32}</style>''',unsafe_allow_html=True)
a,b=st.columns(2)
for col,filename,label in [(a,'mefc.png','MEFC'),(b,'university.png','AL YAMAMAH UNIVERSITY')]:
    with col:
        path=Path(__file__).with_name(filename)
        if path.exists(): st.image(str(path),width=180)
        else: st.subheader(label)
st.title('FiberCast')
st.caption('Machine Learning-Based Sales Forecasting & Production Planning | Graduation Project 1')
st.sidebar.success('Pre-trained model ready • No upload required')
page=st.sidebar.radio('Navigation',['Overview','Production forecast','Model performance','Project team'])
if page=='Overview':
    st.header('Forecasting dashboard')
    for c,l,v in zip(st.columns(4),['Training records (final fit)','Historical months','Products','Safety buffer'],[f['records'],f['months'],len(f['sku']),'40 km']): c.metric(l,v)
    st.info('Public demonstration: customer identities are anonymized. Raw operational records are not published.')
    st.bar_chart(pd.DataFrame(f['scores']).set_index('Model'))
    st.caption('Validation MAE (km); lower is better.')
elif page=='Production forecast':
    st.header('Production recommendation')
    a,b=st.columns(2)
    customer=a.selectbox('Company (anonymized)',list(f['customer'])); sku=b.selectbox('Product / SKU',list(f['sku']))
    month=a.date_input('Order month',value=date(2026,10,1)); demand=b.number_input('Qty Demand (km)',min_value=0,value=340,step=1)
    if st.button('Calculate recommended production',type='primary'):
        origin=date.fromisoformat(f['origin']); t=(month.year-origin.year)*12+month.month-origin.month
        p=math.ceil(max(0,f['intercept']+f['customer'][customer]+f['sku'][sku]+f['weights'][0]*t+f['weights'][1]*demand)); r=p+40
        a,b,c=st.columns(3); a.metric('Predicted Qty Sold',f'{p} km'); b.metric('Safety Buffer','40 km'); c.metric('Recommended Production Qty',f'{r} km')
        if r>demand: st.warning('Recommendation exceeds demand; review before production.')
        if month.replace(day=1)<=date.fromisoformat(f['last']): st.warning('Historical query: not an independent forecast.')
    st.caption('Gross recommendation before inventory deduction. Shortages remain possible.')
elif page=='Model performance':
    st.header('Model performance'); st.write('Selected model: Ridge Regression'); st.caption('24 months training, 6 validation, 6 independent holdout; final model refitted on all 36 months.')
    st.dataframe(pd.DataFrame(f['scores']),hide_index=True)
    m=f['metrics']; a,b,c=st.columns(3); a.metric('MAE',f"{m['MAE']:.2f} km"); b.metric('RMSE',f"{m['RMSE']:.2f} km"); c.metric('R²',f"{m['R2']:.3f}")
    st.warning(f"Holdout shortage rate: {m['Shortage rate']:.1%}. Demand × 62% baseline MAE: {m['Baseline MAE (62% demand)']:.2f} km. Experimental model; not validated for operational deployment.")
    st.caption('Data provenance unverified; no Data Source column.')
else:
    st.header('Developed by'); st.write('Rand Almadi | Intisar Albadri'); st.write('Raghad Alkhalaf | Sara Alnatour'); st.subheader('Supervised by'); st.write('Dr. Murtadha Aldoukhi')
st.divider(); st.caption('Al Yamamah University, Riyadh - Saudi Arabia | FiberCast • MEFC')
