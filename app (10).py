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
[data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"], [data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"] *, [data-testid="collapsedControl"] *, [data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapseButton"] * {color:#000!important;opacity:1!important; -webkit-text-fill-color:#000!important;} [data-testid="stSidebarCollapsedControl"] svg,[data-testid="stExpandSidebarButton"] svg,[data-testid="collapsedControl"] svg{fill:currentColor!important;} [data-testid="stDownloadButton"] button{background:#E87924!important;color:#000!important;border-radius:10px;font-weight:700} [data-testid="stDownloadButton"] button *{color:#000!important}

/* Sidebar arrows must remain visible without hover, on desktop and mobile. */
:is([data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],[data-testid="stExpandSidebarButton"],[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarHeader"],[data-testid="stSidebarCollapseControl"],[data-testid="stSidebarContent"] > div:first-child) :is(button,svg,span),
:is([data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],[data-testid="stExpandSidebarButton"],[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapseControl"]) {color:#000!important;opacity:1!important;visibility:visible!important;-webkit-text-fill-color:#000!important;}
:is([data-testid="stSidebarHeader"],[data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],[data-testid="stExpandSidebarButton"],[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapseControl"]) svg {color:#000!important;fill:#000!important;opacity:1!important;}
[data-testid="stSidebarHeader"] button,[data-testid="stSidebarHeader"] button * {opacity:1!important;color:#000!important;visibility:visible!important;-webkit-text-fill-color:#000!important;}

.fc-alert{display:flex;align-items:center;gap:18px;padding:20px;border:1px solid #e87924;border-left:5px solid #e87924;border-radius:14px;background:#fff8ef;margin:12px 0 18px;color:#173047}.fc-alert.risk{border-color:#c62828;background:#fff4f4}.fc-alert.clear{border-color:#173047;background:#f1f5f9}.fc-alert small,.fc-alert strong,.fc-alert div>span{display:block}.fc-alert small{font-size:11px;letter-spacing:1.5px;font-weight:800}.fc-alert strong{font-size:22px;margin:4px 0}.fc-alert div>span{font-size:14px}.fc-beacon{display:grid;place-items:center;flex:0 0 56px;height:56px;border-radius:50%;font-size:29px;background:#ffe0b8}.fc-alert.risk .fc-beacon{background:#ffd5d5;animation:fc-pulse 1.6s ease-in-out infinite}.fc-alert.advisory .fc-beacon{animation:fc-pulse-amber 1.8s ease-in-out infinite}.fc-alert.clear .fc-beacon{background:#173047;color:white}@keyframes fc-pulse{0%,100%{box-shadow:0 0 0 0 #c6282800;opacity:1}50%{box-shadow:0 0 0 9px #c6282833;opacity:.72}}@keyframes fc-pulse-amber{0%,100%{box-shadow:0 0 0 0 #e8792400}50%{box-shadow:0 0 0 9px #e8792444}}@media(prefers-reduced-motion:reduce){.fc-beacon{animation:none!important}}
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
page=st.sidebar.radio('Navigation',['Production Forecast','KPI & Performance Comparison','Customer Withdrawal Behavior','Project Team'])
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
        st.session_state["forecast_result"]=(customer,sku,year,month,demand)
    if "forecast_result" in st.session_state:
        customer,sku,year,month,demand=st.session_state["forecast_result"]
        angle=2*math.pi*(month-1)/12
        ratio=max(0,min(1,f['intercept']+f['customer'][customer]+f['sku'][sku]+f['numeric']['d']*demand/100+f['numeric']['sin']*math.sin(angle)+f['numeric']['cos']*math.cos(angle)))
        sold=math.ceil(max(0,demand*ratio+f['offset'])); r=sold+40
        for c,l,v in zip(st.columns(3),['Qty Demand','Conservative withdrawal estimate','Safety buffer'],[demand,sold,40]):c.metric(l,f'{v} km')
        st.markdown(f'<div class="result">RECOMMENDED PRODUCTION QTY (BUFFER INCLUDED)<br><strong>{r:,} km</strong></div>',unsafe_allow_html=True)
        st.caption(f'Central withdrawal forecast: {demand*ratio:.0f} km. Estimated reduction versus demand + 40: {demand+40-r:,} km.')
        if pd.Timestamp(year=year,month=month,day=1)<=pd.Timestamp(f['last']):st.info('Historical query: final model fitted on all available months; not independent validation.')
        st.subheader('Smart Production Recommendation')
        st.write(f'Plan {r:,} km for {sku} in {calendar.month_name[month]} {year}. This includes the conservative withdrawal estimate of {sold:,} km and the fixed 40 km buffer.')
        remaining=max(0,demand-r)
        st.metric('Demand not covered by recommendation',f'{remaining:,} km')
        allocation=pd.DataFrame({'Component':['Withdrawal estimate','Safety buffer','Remaining demand'],'Quantity':[sold,40,remaining]})
        chart=px.bar(allocation,x='Quantity',y=['Demand allocation']*3,color='Component',orientation='h',color_discrete_sequence=['#173047','#E87924','#DCE4EB'],text='Quantity')
        chart.update_layout(template='plotly_white',height=180,margin=dict(l=0,r=0,t=10,b=0),legend=dict(orientation='h'),yaxis_title=None,xaxis_title='km')
        st.plotly_chart(chart,use_container_width=True)
        st.subheader('Early Warning System')
        central=math.ceil(demand*ratio)
        alerts=[]
        if r<central: alerts.append(('warning',f'Recommended production is {central-r} km below the central withdrawal forecast. Review shortage exposure.'))
        if r>demand: alerts.append(('warning',f'Recommendation exceeds demand by {r-demand} km because of the fixed buffer.'))
        if remaining: alerts.append(('info',f'{remaining} km of requested demand is not covered. Confirm withdrawal timing before release.'))
        if pd.Timestamp(year=year,month=month,day=1)>pd.Timestamp(f['last']): alerts.append(('info','Future period: customer behavior may change; validate against new orders.'))
        alerts.append(('success','Fixed 40 km safety buffer included once.'))
        needs_review=any(level=='warning' for level,_ in alerts)
        advisory=any(level=='info' for level,_ in alerts)
        state='risk' if needs_review else ('advisory' if advisory else 'clear')
        heading='Action required' if needs_review else ('Planning review advised' if advisory else 'No rule-based warning')
        icon='🚨' if needs_review or advisory else '✓'
        st.markdown(f'<div class="fc-alert {state}" role="status"><span class="fc-beacon" aria-hidden="true">{icon}</span><div><small>PRODUCTION RISK MONITOR</small><strong>{heading}</strong><span>Review the planning notices below before releasing production.</span></div></div>',unsafe_allow_html=True)
        for level,message in alerts: getattr(st,level)(message)
        st.caption('Rule-based planning alerts, not calibrated risk probabilities. Inventory and capacity are not checked.')
        st.subheader('Production Report Generator')
        from io import BytesIO
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        records=[('Company',customer),('Product',sku),('Order period',f'{calendar.month_name[month]} {year}'),('Demand (km)',demand),('Central forecast (km)',central),('Conservative withdrawal estimate (km)',sold),('Safety buffer (km)',40),('Recommended production (km)',r),('Uncovered demand (km)',remaining)]
        pdf=BytesIO(); styles=getSampleStyleSheet(); story=[Paragraph('FiberCast | Production Planning Report',styles['Title']),Paragraph('MEFC / Al Yamamah University',styles['Normal']),Spacer(1,18)]
        table=Table([['Planning variable','Value']]+[[str(a),str(b)] for a,b in records],colWidths=[280,190]); table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#173047')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F1F5F9')]),('BOTTOMPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),9)])); story.extend([table,Spacer(1,16),Paragraph('Planning alerts',styles['Heading2'])]); story.extend(Paragraph(html.escape(message),styles['Normal']) for _,message in alerts); story.extend([Spacer(1,12),Paragraph('Gross planning estimate; inventory and capacity not checked. Not a guaranteed production outcome.',styles['Normal'])]); SimpleDocTemplate(pdf,pagesize=A4).build(story)
        excel=BytesIO()
        with pd.ExcelWriter(excel,engine='openpyxl') as writer:
            pd.DataFrame(records,columns=['Planning variable','Value']).to_excel(writer,index=False,sheet_name='Recommendation')
            pd.DataFrame(alerts,columns=['Type','Message']).to_excel(writer,index=False,sheet_name='Alerts')
            from openpyxl.styles import Font, PatternFill
            for ws in writer.book.worksheets:
                ws.freeze_panes='A2'; ws.column_dimensions['A'].width=43; ws.column_dimensions['B'].width=100
                for cell in ws[1]: cell.fill=PatternFill('solid',fgColor='173047'); cell.font=Font(color='FFFFFF',bold=True)
        a,b=st.columns(2)
        a.download_button('Download PDF Report',pdf.getvalue(),file_name='FiberCast_Report.pdf',mime='application/pdf')
        b.download_button('Export to Excel',excel.getvalue(),file_name='FiberCast_Report.xlsx',mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    st.caption('Gross recommendation before inventory deduction. Conservative estimate is not the mean forecast. Future years assume stable customer behavior and repeating calendar-month effects; shortages remain possible.')
elif page=='KPI & Performance Comparison':
    st.header('KPI & Performance Comparison')
    k=f['kpi']
    raw=pd.DataFrame(f['historical_replay'])
    st.caption('October 2023 – September 2026 | Historical model replay, including training data; not independent validation.')
    raw['Month']=pd.to_datetime(raw.Month)
    a,b,c=st.columns(3)
    year=a.selectbox('Year',['All Years']+sorted(raw.Month.dt.year.unique().tolist()),key='ky')
    if year!='All Years': raw=raw[raw.Month.dt.year==year]
    month=b.selectbox('Month',['All Months']+sorted(raw.Month.dt.month.unique().tolist()),format_func=lambda v:calendar.month_name[v] if isinstance(v,int) else v,key='km')
    if month!='All Months': raw=raw[raw.Month.dt.month==month]
    product=c.selectbox('Product',['All Products']+sorted(raw.SKU.unique()),key='kp')
    if product!='All Products': raw=raw[raw.SKU==product]
    mode=st.radio('Compare by',['By Month','By Year','By Product'],horizontal=True)
    actual=int(raw['Actual production'].sum()); proposed=int(raw['Recommended production'].sum())
    for c,label,value in zip(st.columns(4),['Current Production','Recommended Production','Production Reduction','Production Difference'],[f'{actual:,} km',f'{proposed:,} km',f'{(1-proposed/actual):.2%}' if actual else 'N/A',f'{actual-proposed:,} km']): c.metric(label,value)
    raw['Year']=raw.Month.dt.year.astype(str)
    key={'By Month':'Month','By Year':'Year','By Product':'SKU'}[mode]
    labels=['Actual production','Recommended production']
    df=raw.groupby(key)[labels].sum().reset_index()
    if key=='Month': df[key]=df[key].dt.strftime('%b %Y')
    import plotly.graph_objects as go
    import streamlit.components.v1 as components
    fig=go.Figure()
    for label,color,name in zip(labels,['#173047','#E87924'],['Current MEFC','FiberCast']):
        fig.add_bar(name=name,y=df[key],x=df[label],orientation='h',marker_color=color,text=df[label].map(lambda v:f'{v:,}'),textposition='outside',cliponaxis=False,hovertemplate='%{y}<br>%{x:,} km<extra>'+name+'</extra>')
    height=max(330,55*len(df)+110)
    fig.update_layout(barmode='group',template='plotly_white',height=height,margin=dict(l=95,r=65,t=75,b=50),legend=dict(orientation='h',y=1.04),xaxis=dict(title='Production (km)',range=[0,max(1,df[labels].max().max())*1.28]),yaxis=dict(autorange='reversed'),font=dict(color='#173047'),bargap=.34)
    fig.frames=[go.Frame(data=[go.Bar(x=[float(v)*i/20 for v in df[label]],text=[f'{int(v*i/20):,}' for v in df[label]]) for label in labels],name=str(i)) for i in range(21)]
    fig.update_layout(updatemenus=[dict(type='buttons',showactive=False,x=1,y=1.08,xanchor='right',buttons=[dict(label='Replay',method='animate',args=[None,dict(frame=dict(duration=35,redraw=True),transition=dict(duration=0),fromcurrent=False)])])])
    components.html(fig.to_html(full_html=True,include_plotlyjs=True,auto_play=True,animation_opts=dict(frame=dict(duration=35,redraw=True),transition=dict(duration=0)),config={'responsive':True}),height=min(height+25,650),scrolling=True)
    st.dataframe(pd.DataFrame({'KPI':['Gross excess above withdrawals (km)','Gross shortage versus withdrawals (km)'],'Actual':[raw['Actual excess'].sum(),raw['Actual shortage'].sum()],'Proposed':[raw['Proposed excess'].sum(),raw['Proposed shortage'].sum()]}),hide_index=True,use_container_width=True)
    st.info(f"Proposed shortage orders: {raw['Shortage orders'].sum()} / {raw['Orders'].sum()}. Overall independent central forecast MAE: {k['mae']:.2f} km.")
    st.caption('Counterfactual quantities, not realized savings. Excludes inventory, defects and returns. Historical data provenance unverified.')
elif page=='Customer Withdrawal Behavior':
    st.header('Customer Withdrawal Behavior')
    st.caption('Historical workbook totals • October 2023–September 2026. Data provenance unverified.')
    hist=pd.DataFrame(f['historical_replay']); hist['Month']=pd.to_datetime(hist.Month)
    a,b,c=st.columns(3)
    year=a.selectbox('Year',['All Years']+sorted(hist.Month.dt.year.unique().tolist()),key='wy')
    if year!='All Years': hist=hist[hist.Month.dt.year==year]
    month=b.selectbox('Month',['All Months']+sorted(hist.Month.dt.month.unique().tolist()),format_func=lambda v:calendar.month_name[v] if isinstance(v,int) else v,key='wm')
    if month!='All Months': hist=hist[hist.Month.dt.month==month]
    product=c.selectbox('Product',['All Products']+sorted(hist.SKU.unique()),key='wp')
    if product!='All Products': hist=hist[hist.SKU==product]
    hist=hist.groupby('SKU')[['demand','sold']].sum().reset_index()
    hist['Unwithdrawn demand']=hist.demand-hist.sold; hist['Withdrawn']=hist.sold
    hist['Withdrawal rate']=100*hist.sold/hist.demand
    a,b,c=st.columns(3); a.metric('Total Demand',f'{hist.demand.sum():,} km'); b.metric('Total Withdrawn',f'{hist.sold.sum():,} km'); c.metric('Withdrawal Rate',f'{100*hist.sold.sum()/hist.demand.sum():.1f}%')
    import plotly.graph_objects as go
    fig=go.Figure()
    for name,vals,color in [('Actual Withdrawal',hist['Withdrawal rate'],'#173047'),('Unwithdrawn Demand',100-hist['Withdrawal rate'],'#E87924')]:
        fig.add_bar(name=name,y=hist.SKU,x=vals,orientation='h',marker_color=color,text=[f'{v:.1f}%' for v in vals],textposition='inside',hovertemplate='%{y}<br>%{x:.2f}%<extra>'+name+'</extra>')
    fig.update_layout(barmode='stack',template='plotly_white',legend=dict(orientation='h'),font=dict(color='#173047'),xaxis=dict(range=[0,100],ticksuffix='%'),height=max(300,65*len(hist)+100))
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(hist[['SKU','demand','sold','Unwithdrawn demand','Withdrawal rate']].rename(columns={'demand':'Demand (km)','sold':'Withdrawn (km)','Withdrawal rate':'Withdrawal rate (%)'}).round(2),hide_index=True,use_container_width=True)
    st.caption('Withdrawal rate = total sold / total demand. Unwithdrawn demand is not necessarily cancelled or inventory.')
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
