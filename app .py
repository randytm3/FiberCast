import streamlit as st
import pandas as pd
import plotly.express as px
from model import load,train,predict
import io
st.set_page_config(page_title='FiberCast | MEFC',page_icon='📊',layout='wide')
st.markdown('''<style>.stApp{background:#f5f7fa;color:#173047} [data-testid="stMetric"]{background:white;border:1px solid #e1e7ee;border-radius:12px;padding:16px} h1,h2,h3{color:#173047}</style>''',unsafe_allow_html=True)
a,b=st.columns(2)
from pathlib import Path
for col,path,label in [(a,'mefc.png','MEFC'),(b,'university.png','AL YAMAMAH UNIVERSITY')]:
    with col:
        if Path(path).exists(): st.image(path,width=180)
        else: st.subheader(label)
st.title('FiberCast')
st.caption('Machine Learning-Based Sales Forecasting & Production Planning | Graduation Project 1')
file=st.sidebar.file_uploader('Upload MEFC Excel workbook',type=['xlsx'])
st.sidebar.caption('Safety buffer: 40 km • Workbook is processed in memory')
if not file: st.info('Upload your latest MEFC workbook to activate the dashboard.'); st.stop()
@st.cache_data(show_spinner='Training forecasting model…')
def prepare(data):
    sheets,d,origin,removed=load(io.BytesIO(data)); return sheets,d,origin,removed,train(d)
try: sheets,d,origin,removed,result=prepare(file.getvalue())
except Exception as e: st.error(str(e)); st.stop()
m,name,scores,test,metrics=result
page=st.sidebar.radio('Navigation',['Overview','Production forecast','Model performance','Operations data','Project team'])
if page=='Overview':
    st.header('Operations dashboard'); c=st.columns(4)
    for col,label,value in zip(c,['Total sold (km)','Total demand (km)','Sales records','Months'],[d.Sold.sum(),d.Demand.sum(),len(d),d.Month.nunique()]): col.metric(label,f'{value:,.0f}')
    monthly=d.groupby('Month')[['Sold','Demand','Produced']].sum().reset_index(); st.plotly_chart(px.line(monthly,x='Month',y=['Sold','Demand','Produced'],markers=True),use_container_width=True)
    st.plotly_chart(px.bar(d.groupby('SKU',as_index=False).Sold.sum(),x='SKU',y='Sold',color='SKU'),use_container_width=True)
elif page=='Production forecast':
    st.header('Production recommendation'); a,b=st.columns(2)
    customer=a.selectbox('Company',sorted(d.Customer.unique())); sku=b.selectbox('Product / SKU',sorted(d.SKU.unique())); month=a.date_input('Order month',value=(d.Month.max()+pd.offsets.MonthBegin()).date()); demand=b.number_input('Qty demand (km)',min_value=0, value=340,step=1)
    if st.button('Calculate recommended production',type='primary'):
        p,r=predict(m,origin,customer,sku,month,demand); a,b,c=st.columns(3); a.metric('Predicted Qty Sold',f'{p} km'); b.metric('Safety buffer','40 km'); c.metric('Recommended Production Qty',f'{r} km')
        if r>demand: st.warning('Recommendation exceeds order demand; review before releasing production.')
        if pd.Timestamp(month)<=d.Month.max(): st.warning('Historical query: final model has seen historical data. This is not an independent forecast.')
        match=d[(d.Customer==customer)&(d.SKU==sku)&(d.Month==pd.Timestamp(month).to_period('M').to_timestamp())&(d.Demand==demand)]
        if len(match): st.dataframe(match[['Month','Customer','SKU','Demand','Sold','Produced']],hide_index=True)
    st.caption('Gross production recommendation before inventory allocation; no guarantee against shortage.')
elif page=='Model performance':
    st.header('Chronological model evaluation'); st.write('Selected model:',name); st.write('First 24 months training • next 6 validation • final 6 holdout; deployment refitted on all records.')
    st.dataframe(scores,hide_index=True); st.json(metrics); st.plotly_chart(px.scatter(test,x='Sold',y='Predicted Sold',color='SKU'),use_container_width=True); st.dataframe(test[['Month','Customer','SKU','Sold','Predicted Sold','Recommended Production','Shortage','Surplus']],hide_index=True); st.download_button('Download holdout results',test.to_csv(index=False),'holdout.csv'); st.caption(f'Cleaning removed {removed} rows. Data Source absent: provenance unverified.')
elif page=='Operations data':
    sheet=st.selectbox('Sheet',list(sheets)); data=sheets[sheet]; st.dataframe(data,hide_index=True); numeric=data.select_dtypes('number').columns.tolist()
    if 'Month' in data and numeric:
        metric=st.selectbox('Metric',numeric); agg=st.selectbox('Aggregation',['Sum','Mean'],index=1); grouped=data.groupby('Month')[metric].agg(agg.lower()).reset_index(); st.plotly_chart(px.line(grouped,x='Month',y=metric),use_container_width=True)
else:
    st.header('Developed by'); st.table(pd.DataFrame({'Student':['Rand Almadi','Intisar Albadri','Raghad Alkhalaf','Sara Alnatour'],'Student ID':['202322094','202322028','202212591','202312273']})); st.subheader('Supervised by'); st.write('Dr. Murtadha Aldoukhi')
st.divider(); st.caption('Al Yamamah University, Riyadh - Saudi Arabia | FiberCast • MEFC')
