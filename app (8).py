import json, math, calendar, base64, html
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title='FiberCast | MEFC',page_icon='📊',layout='wide')
root=Path(__file__).parent
f=json.loads((root/'forecast.json').read_text())
st.markdown('''<style>
.stApp,[data-testid="stHeader"]{background:#fff;color:#173047} [data-testid="stSidebar"]{background:#f1f5f9} [data-testid="stMarkdownContainer"],h1,h2,h3,label,[data-testid="stMetricLabel"],[data-testid="stMetricValue"]{color:#173047!important} [data-testid="stMetric"]{background:#fff;border:1px solid #dbe4ec;border-top:4px solid #ed8b35;border-radius:14px;padding:18px} [data-baseweb="select"]>div,[data-baseweb="input"]>div{background:#f4f7fa!important;color:#173047!important} .stButton button{background:#e87924;color:white;border:0;border-radius:10px;font-weight:700} .hero{background:#173047;color:white;border-radius:18px;padding:28px;margin:12px 0 24px}.hero h1{color:white!important;margin:0}.hero p{color:#dce8f2;margin:8px 0}.result{background:#173047;color:white;border-radius:16px;padding:24px;text-align:center;margin:18px 0}.result strong{font-size:48px;color:#ffb66f}.block-container{padding-top:2rem;max-width:1200px}

.brand-row{display:flex;align-items:center;justify-content:space-between;gap:24px;margin:0 0 24px;width:100%}.brand-row>div{width: min(38%,340px);height:145px;display:flex;align-items:center;justify-content:flex-start}.brand-row>div:last-child{justify-content:flex-end}.brand-row img{width:100%;height:100%;object-fit:contain;object-position:left center}.brand-row>div:last-child img{object-position:right center}
@media(max-width:600px){.brand-row{gap:12px}.brand-row>div{width:46%;height:90px}}
[data-baseweb="select"] *,[data-baseweb="input"] *,[data-baseweb="popover"] *,[role="listbox"] *,[role="option"]{color:#173047!important} [data-baseweb="popover"],[role="listbox"],[role="option"]{background:#fff!important} [role="option"]:hover,[role="option"][aria-selected="true"]{background:#173047!important;color:#fff!important} [role="option"]:hover *,[role="option"][aria-selected="true"] *{color:#fff!important} [data-baseweb="select"]>div:focus-within,[data-baseweb="input"]>div:focus-within{border-color:#173047!important;box-shadow:0 0 0 1px #173047!important} [data-testid="stSidebar"]{background:#fff!important} [data-testid="stSidebar"] *{color:#173047} .stButton button,[data-testid="stFormSubmitButton"] button{background:#173047!important;color:white!important;border:1px solid #173047!important} [data-testid="stFormSubmitButton"] button:hover{background:#e87924!important;border-color:#e87924!important}

.block-container{max-width:1320px;padding:2.2rem 3rem 3rem} .brand-row{margin-bottom:18px;border-bottom:1px solid #17304722;padding-bottom:16px}.brand-row>div{height:110px;width:min(42%,330px)}
.hero{position:relative;overflow:hidden;min-height:250px;display:flex;flex-direction:column;justify-content:center;padding:42px;background:linear-gradient(115deg,#10283d 0%,#173047 64%,#173047 100%);box-shadow:0 12px 28px #17304720}.hero h1{font-size:clamp(42px,6vw,76px);letter-spacing:-3px;line-height:1.05}.hero p{max-width:62%;font-size:17px}.hero .eyebrow{color:#ffb66f;font-size:12px;letter-spacing:2px;font-weight:800;margin-bottom:18px}.hero .fiber-art{position:absolute;right:0;top:0;width:43%;height:100%;pointer-events:none;opacity:.85}.hero>*:not(.fiber-art){position:relative;z-index:1}
[data-testid="stSidebar"]{border-right:1px solid #17304720}.stRadio [role="radiogroup"]{gap:9px}.stRadio label{padding:10px 12px;border-radius:9px}.stRadio label:has(input:checked){background:#173047!important}.stRadio label:has(input:checked) *{color:white!important}.stRadio label:has(input:checked)>div:first-child{background:#e87924!important;border-color:#e87924!important}
[data-testid="stMetric"]{box-shadow:0 5px 18px #1730470a;border-top:3px solid #e87924;padding:22px}.stForm{border:1px solid #17304725!important;border-radius:18px!important;padding:28px!important;box-shadow:0 8px 24px #1730470b}.result{padding:35px;background:linear-gradient(120deg,#10283d,#173047);border-bottom:5px solid #e87924}.result strong{font-size:64px}.team-card{border:1px solid #17304720;border-radius:16px;padding:25px;margin:8px 0 12px;background:white;box-shadow:0 5px 18px #1730470b}.team-card .initials{background:#173047;color:white;border-radius:12px;width:48px;height:48px;display:grid;place-items:center;font-weight:700;margin-bottom:16px}.team-card h3{margin:0;font-size:21px}.team-card p{color:#173047;margin:5px 0}.team-card small{color:#e87924;font-weight:700;letter-spacing:1px}.advisor{border-left:5px solid #e87924;padding:20px 25px;background:#173047;color:white;border-radius:12px;margin-top:18px}.advisor strong{font-size:24px}.advisor small{color:#ffb66f;letter-spacing:1px}.stFormSubmitButton button{min-height:48px;width:100%}
@media(max-width:700px){.block-container{padding:1rem}.hero{padding:25px;min-height:210px}.hero p{max-width:85%;font-size:14px}.hero .fiber-art{opacity:.25;width:60%}.brand-row>div{height:80px}}

/* Keep forecast submit button legible in every interaction state. */
[data-testid="stFormSubmitButton"] button, [data-testid="stFormSubmitButton"] button:hover, [data-testid="stFormSubmitButton"] button:focus, [data-testid="stFormSubmitButton"] button:active, [data-testid="stFormSubmitButton"] button:focus-visible {background:#E87924!important;color:#000000!important;border:1px solid #E87924!important;font-weight:700!important;}
[data-testid="stFormSubmitButton"] button *, [data-testid="stFormSubmitButton"] button:hover *, [data-testid="stFormSubmitButton"] button:focus *, [data-testid="stFormSubmitButton"] button:active * {color:#000000!important;-webkit-text-fill-color:#000000!important;font-weight:700!important;opacity:1!important;}
[data-testid="stFormSubmitButton"] button:focus-visible {outline:2px solid #173047!important;outline-offset:3px;}
</style>''',unsafe_allow_html=True)
def logo(filename, label):
    path=root/filename
    if path.exists():
        encoded=base64.b64encode(path.read_bytes()).decode('ascii')
        return f'<img src="data:image/png;base64,{encoded}" alt="{html.escape(label)}">'
    return f'<strong>{html.escape(label)}</strong>'
st.markdown('<div class="brand-row"><div>'+logo('mefc.png','MEFC')+'</div><div>'+logo('university.png','Al Yamamah University')+'</div></div>',unsafe_allow_html=True)
st.markdown('<div class="hero"><svg class="fiber-art" viewBox="0 0 420 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M 420 30 C 260 30, 235 210, 35 120" stroke="#e87924" stroke-width="1.4" opacity="0.4" fill="none"/><circle cx="35" cy="120" r="2.5" fill="#ffb66f"/><path d="M 420 42 C 260 42, 235 205, 35 124" stroke="#ffffff" stroke-width="1.9" opacity="0.53" fill="none"/><circle cx="35" cy="124" r="2.5" fill="#ffb66f"/><path d="M 420 54 C 260 54, 235 200, 35 128" stroke="#ffb66f" stroke-width="2.4" opacity="0.66" fill="none"/><circle cx="35" cy="128" r="2.5" fill="#ffb66f"/><path d="M 420 66 C 260 66, 235 195, 35 132" stroke="#e87924" stroke-width="1.4" opacity="0.79" fill="none"/><circle cx="35" cy="132" r="2.5" fill="#ffb66f"/><path d="M 420 78 C 260 78, 235 190, 35 136" stroke="#ffffff" stroke-width="1.9" opacity="0.4" fill="none"/><circle cx="35" cy="136" r="2.5" fill="#ffb66f"/><path d="M 420 90 C 260 90, 235 185, 35 140" stroke="#ffb66f" stroke-width="2.4" opacity="0.53" fill="none"/><circle cx="35" cy="140" r="2.5" fill="#ffb66f"/><path d="M 420 102 C 260 102, 235 180, 35 144" stroke="#e87924" stroke-width="1.4" opacity="0.66" fill="none"/><circle cx="35" cy="144" r="2.5" fill="#ffb66f"/><path d="M 420 114 C 260 114, 235 175, 35 148" stroke="#ffffff" stroke-width="1.9" opacity="0.79" fill="none"/><circle cx="35" cy="148" r="2.5" fill="#ffb66f"/><path d="M 420 126 C 260 126, 235 170, 35 152" stroke="#ffb66f" stroke-width="2.4" opacity="0.4" fill="none"/><circle cx="35" cy="152" r="2.5" fill="#ffb66f"/><path d="M 420 138 C 260 138, 235 165, 35 156" stroke="#e87924" stroke-width="1.4" opacity="0.53" fill="none"/><circle cx="35" cy="156" r="2.5" fill="#ffb66f"/><path d="M 420 150 C 260 150, 235 160, 35 160" stroke="#ffffff" stroke-width="1.9" opacity="0.66" fill="none"/><circle cx="35" cy="160" r="2.5" fill="#ffb66f"/><path d="M 420 162 C 260 162, 235 155, 35 164" stroke="#ffb66f" stroke-width="2.4" opacity="0.79" fill="none"/><circle cx="35" cy="164" r="2.5" fill="#ffb66f"/><path d="M 420 174 C 260 174, 235 150, 35 168" stroke="#e87924" stroke-width="1.4" opacity="0.4" fill="none"/><circle cx="35" cy="168" r="2.5" fill="#ffb66f"/><path d="M 420 186 C 260 186, 235 145, 35 172" stroke="#ffffff" stroke-width="1.9" opacity="0.53" fill="none"/><circle cx="35" cy="172" r="2.5" fill="#ffb66f"/><path d="M 420 198 C 260 198, 235 140, 35 176" stroke="#ffb66f" stroke-width="2.4" opacity="0.66" fill="none"/><circle cx="35" cy="176" r="2.5" fill="#ffb66f"/><path d="M 420 210 C 260 210, 235 135, 35 180" stroke="#e87924" stroke-width="1.4" opacity="0.79" fill="none"/><circle cx="35" cy="180" r="2.5" fill="#ffb66f"/><path d="M 420 222 C 260 222, 235 130, 35 184" stroke="#ffffff" stroke-width="1.9" opacity="0.4" fill="none"/><circle cx="35" cy="184" r="2.5" fill="#ffb66f"/></svg><div class="eyebrow">GRADUATION PROJECT 1 / MEFC</div><h1>FiberCast</h1><p>Machine Learning-Based Sales Forecasting & Production Planning</p></div>',unsafe_allow_html=True)
st.sidebar.title('FiberCast')
st.sidebar.caption('PRODUCTION INTELLIGENCE')
page=st.sidebar.radio('Navigation',['Production Forecast','KPI & Performance Comparison','Project Team'])
st.sidebar.success('Pre-trained model • Ready to use')
st.sidebar.caption('Safety buffer: 40 km')
if page=='Production Forecast':
    st.header('Production forecast')
    st.caption('Conservative withdrawal planning estimate based on customer behavior. A fixed 40 km safety buffer is added once.')
    with st.form('forecast'):
        a,b=st.columns(2)
        customer=a.selectbox('Company',list(f['customer']));sku=b.selectbox('Product / SKU',list(f['sku']))
        year=a.selectbox('Order year',list(range(2023,2101)),index=3);month=b.selectbox('Order month',list(range(1,13)),index=9,format_func=lambda x:calendar.month_name[x]);demand=st.number_input('Qty Demand (km)',min_value=0,value=340,step=1)
        submitted=st.form_submit_button('Calculate Recommended Production',type='primary')
    if submitted:
        angle=2*math.pi*(month-1)/12
        ratio=max(0,min(1,f['intercept']+f['customer'][customer]+f['sku'][sku]+f['numeric']['d']*demand/100+f['numeric']['sin']*math.sin(angle)+f['numeric']['cos']*math.cos(angle)))
        sold=math.ceil(max(0,demand*ratio+f['offset'])); r=sold+40
        for c,l,v in zip(st.columns(3),['Qty Demand','Conservative withdrawal estimate','Safety buffer'],[demand,sold,40]):c.metric(l,f'{v} km')
        st.markdown(f'<div class="result">RECOMMENDED PRODUCTION QTY (BUFFER INCLUDED)<br><strong>{r:,} km</strong></div>',unsafe_allow_html=True)
        st.caption(f'Central withdrawal forecast: {demand*ratio:.0f} km. Estimated reduction versus demand + 40: {demand+40-r:,} km.')
        if pd.Timestamp(year=year,month=month,day=1)<=pd.Timestamp(f['last']):st.info('Historical query: final model fitted on all available months; not independent validation.')
    st.caption('Gross recommendation before inventory deduction. Conservative estimate is not the mean forecast. Future years assume stable customer behavior and repeating calendar-month effects; shortages remain possible.')
elif page=='KPI & Performance Comparison':
    st.header('KPI & Performance Comparison')
    st.caption('Independent historical backtest • April–September 2026 • 30 orders. Actual production from Sales sheet (prodouced column); proposed production from model trained only on earlier months.')
    k=f['kpi']
    raw=pd.DataFrame(k['product_monthly'])
    a,b=st.columns(2)
    mode=a.radio('Compare by',['By Month','By Product'],horizontal=True)
    product=b.selectbox('Filter by Product',['All Products']+sorted(raw.SKU.unique()))
    if product!='All Products': raw=raw[raw.SKU==product]
    actual=int(raw['Actual production'].sum()); proposed=int(raw['Recommended production'].sum())
    for c,label,value in zip(st.columns(4),['Current Production','Recommended Production','Production Reduction','Production Difference'],[f'{actual:,} km',f'{proposed:,} km',f'{(1-proposed/actual):.2%}' if actual else 'N/A',f'{actual-proposed:,} km']): c.metric(label,value)
    key='Month' if mode=='By Month' else 'SKU'
    df=raw.groupby(key)[['Actual production','Recommended production']].sum().reset_index()
    if key=='Month': df[key]=pd.to_datetime(df[key]).dt.strftime('%b %Y')
    import plotly.graph_objects as go
    import streamlit.components.v1 as components
    fig=go.Figure()
    labels=['Actual production','Recommended production']
    for label,color,name in zip(labels,['#173047','#E87924'],['Current MEFC','FiberCast']):
        fig.add_bar(name=name,y=df[key],x=df[label],orientation='h',marker_color=color,text=df[label].map(lambda v:f'{v:,}'),textposition='outside',cliponaxis=False,hovertemplate='%{y}<br>%{x:,} km<extra>'+name+'</extra>')
    fig.update_layout(barmode='group',template='plotly_white',height=max(330,85*len(df)+110),margin=dict(l=120,r=80,t=65,b=50),legend=dict(orientation='h',y=1.12),xaxis=dict(title='Production (km)',range=[0,max(1,df[labels].max().max())*1.25]),yaxis=dict(autorange='reversed'),font=dict(color='#173047'),bargap=.34)
    fig.frames=[go.Frame(data=[go.Bar(x=[float(v)*i/20 for v in df[label]],text=[f'{int(v*i/20):,}' for v in df[label]]) for label in labels],name=str(i)) for i in range(21)]
    fig.update_layout(updatemenus=[dict(type='buttons',showactive=False,x=1,y=1.12,xanchor='right',buttons=[dict(label='Replay',method='animate',args=[None,dict(frame=dict(duration=35,redraw=True),transition=dict(duration=0),fromcurrent=False)])])])
    components.html(fig.to_html(full_html=True,include_plotlyjs=True,auto_play=True,animation_opts=dict(frame=dict(duration=35,redraw=True),transition=dict(duration=0))),height=max(350,85*len(df)+130))
    st.dataframe(pd.DataFrame({'KPI':['Gross excess above withdrawals (km)','Gross shortage versus withdrawals (km)'],'Actual':[raw['Actual excess'].sum(),raw['Actual shortage'].sum()],'Proposed':[raw['Proposed excess'].sum(),raw['Proposed shortage'].sum()]}),hide_index=True,use_container_width=True)
    st.info(f"Proposed shortage orders: {raw['Shortage orders'].sum()} / {raw['Orders'].sum()}. Overall central withdrawal forecast MAE: {k['mae']:.2f} km.")
    st.caption('Counterfactual estimates, not realized savings or closing inventory. Excludes defects, inventory availability and returns. Historical data provenance unverified. Lower-tail adjustment calibrated on months 25–30; test months 31–36. Model: '+f['model'])
else:
    st.header('Meet the project team')
    st.caption('Developed by • Industrial Engineering Graduation Project')
    names=['Rand Almadi','Intisar Albadri','Raghad Alkhalaf','Sara Alnatour']
    ids=['202322094','202322028','202212591','202312273']
    for row in range(2):
        for c,n,i in zip(st.columns(2),names[row*2:row*2+2],ids[row*2:row*2+2]):
            initials=''.join(x[0] for x in n.split())
            c.markdown(f'<div class="team-card"><div class="initials">{initials}</div><small>PROJECT TEAM</small><h3>{n}</h3><p>Student ID · {i}</p></div>',unsafe_allow_html=True)
    st.markdown('<div class="advisor"><small>SUPERVISED BY</small><br><strong>Dr. Murtadha Aldoukhi</strong><br>Al Yamamah University · Riyadh, Saudi Arabia</div>',unsafe_allow_html=True)
st.divider();st.caption('Al Yamamah University, Riyadh - Saudi Arabia | FiberCast • MEFC')
