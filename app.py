import json, math, calendar
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title='FiberCast | MEFC',page_icon='📊',layout='wide')
root=Path(__file__).parent
f=json.loads((root/'forecast.json').read_text())
st.markdown('''<style>
.stApp,[data-testid="stHeader"]{background:#fff;color:#173047} [data-testid="stSidebar"]{background:#f1f5f9} [data-testid="stMarkdownContainer"],h1,h2,h3,label,[data-testid="stMetricLabel"],[data-testid="stMetricValue"]{color:#173047!important} [data-testid="stMetric"]{background:#fff;border:1px solid #dbe4ec;border-top:4px solid #ed8b35;border-radius:14px;padding:18px} [data-baseweb="select"]>div,[data-baseweb="input"]>div{background:#f4f7fa!important;color:#173047!important} .stButton button{background:#e87924;color:white;border:0;border-radius:10px;font-weight:700} .hero{background:#173047;color:white;border-radius:18px;padding:28px;margin:12px 0 24px}.hero h1{color:white!important;margin:0}.hero p{color:#dce8f2;margin:8px 0}.result{background:#173047;color:white;border-radius:16px;padding:24px;text-align:center;margin:18px 0}.result strong{font-size:48px;color:#ffb66f}.block-container{padding-top:2rem;max-width:1200px}
</style>''',unsafe_allow_html=True)
a,b=st.columns(2)
for col,filename,label in [(a,'mefc.png','MEFC'),(b,'university.png','AL YAMAMAH UNIVERSITY')]:
    with col:
        if (root/filename).exists(): st.image(str(root/filename),width=180)
        else: st.subheader(label)
st.markdown('<div class="hero"><div style="color:#ffb66f;font-weight:bold">GRADUATION PROJECT 1 • MEFC</div><h1>FiberCast</h1><p>Machine Learning-Based Sales Forecasting & Production Planning</p></div>',unsafe_allow_html=True)
st.sidebar.title('FiberCast')
st.sidebar.caption('PRODUCTION INTELLIGENCE')
page=st.sidebar.radio('Navigation',['Overview','Production forecast','Model performance','Project team'])
st.sidebar.success('Pre-trained model • Ready to use')
st.sidebar.caption('Safety buffer: 40 km')
if page=='Overview':
    st.header('Operations overview')
    for c,l,v in zip(st.columns(4),['Sales records','Historical months','Products','Companies'],[f['records'],f['months'],len(f['sku']),len(f['customer'])]): c.metric(l,v)
    st.subheader('Forecast model comparison')
    fig=px.bar(pd.DataFrame(f['scores']),x='Model',y='Validation MAE',text_auto='.2f',color='Model',color_discrete_sequence=['#e87924','#173047','#8da5b8'],template='plotly_white');fig.update_layout(showlegend=False,yaxis_title='MAE (km)');st.plotly_chart(fig,use_container_width=True)
    st.caption('Lower MAE is better. Raw operational records are not included.')
elif page=='Production forecast':
    st.header('Production forecast')
    st.caption('Enter order details to calculate the recommended gross production quantity.')
    with st.form('forecast'):
        a,b=st.columns(2)
        customer=a.selectbox('Company',list(f['customer']));sku=b.selectbox('Product / SKU',list(f['sku']))
        year=a.selectbox('Order year',list(range(2023,2036)),index=3);month=b.selectbox('Order month',list(range(1,13)),index=9,format_func=lambda x:calendar.month_name[x]);demand=st.number_input('Qty Demand (km)',min_value=0,value=340,step=1)
        submitted=st.form_submit_button('Calculate recommended production',type='primary')
    if submitted:
        origin=pd.Timestamp(f['origin']);t=(year-origin.year)*12+month-origin.month
        p=math.ceil(max(0,f['intercept']+f['customer'][customer]+f['sku'][sku]+f['weights'][0]*t+f['weights'][1]*demand));r=p+40
        for c,l,v in zip(st.columns(3),['Qty Demand','Predicted Qty Sold','Safety Buffer'],[demand,p,40]):c.metric(l,f'{v} km')
        st.markdown(f'<div class="result">RECOMMENDED PRODUCTION QTY<br><strong>{r:,} km</strong></div>',unsafe_allow_html=True)
        if r>demand:st.warning('Recommendation exceeds demand; review before production.')
        if pd.Timestamp(year=year,month=month,day=1)<=pd.Timestamp(f['last']):st.warning('Historical query: not an independent forecast.')
    st.caption('Gross recommendation before inventory deduction. Shortages remain possible.')
elif page=='Model performance':
    st.header('Model performance');st.write('Selected model: Ridge Regression');st.caption('24 months training • 6 validation • 6 independent holdout; final model refitted on all 36 months.')
    m=f['metrics'];a,b,c=st.columns(3);a.metric('MAE',f"{m['MAE']:.2f} km");b.metric('RMSE',f"{m['RMSE']:.2f} km");c.metric('R²',f"{m['R2']:.3f}")
    st.dataframe(pd.DataFrame(f['scores']),hide_index=True);st.warning(f"Holdout shortage rate: {m['Shortage rate']:.1%}. Demand × 62% baseline MAE: {m['Baseline MAE (62% demand)']:.2f} km. Experimental model; not validated for operational deployment.");st.caption('Data provenance unverified; no Data Source column.')
else:
    st.header('Developed by')
    for c,n,i in zip(st.columns(2)*2,['Rand Almadi','Intisar Albadri','Raghad Alkhalaf','Sara Alnatour'],['202322094','202322028','202212591','202312273']):
        with c:st.subheader(n);st.caption(i)
    st.subheader('Supervised by');st.write('Dr. Murtadha Aldoukhi')
st.divider();st.caption('Al Yamamah University, Riyadh - Saudi Arabia | FiberCast • MEFC')
