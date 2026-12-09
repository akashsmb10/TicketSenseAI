import os,json
import pandas as pd
import streamlit as st
from core import analyze,dataset,evaluate
st.set_page_config(page_title='TicketSense AI V2',page_icon='🎫',layout='wide')
st.title('TicketSense AI | Service desk intelligence')
st.caption('V2 • Synthetic-data prototype • Human approval required')
if 'history' not in st.session_state: st.session_state.history=[]
history=st.session_state.history
with st.sidebar:
 st.header('Workspace')
 st.info('Use synthetic or non-sensitive tickets only. External LLM is optional.')
 live=st.checkbox('Enable external LLM (partially redacted text sent to provider)')
 key=st.text_input('API key',type='password') if live else None
 if st.button('Clear session'): history.clear()
 st.caption('No automatic remediation or external ticket assignment.')
a,b,c=st.tabs(['Ticket triage','Operations overview','Model evaluation'])
with a:
 text=st.text_area('Describe the support issue',max_chars=4000,placeholder='Example: My VPN connection keeps dropping.')
 if st.button('Analyze ticket',type='primary'):
  try:
   with st.spinner('Analyzing ticket...'):
    result=analyze(text,live,key or os.getenv('OPENAI_API_KEY')); history.append(result.model_dump() if hasattr(result,'model_dump') else result.dict())
  except ValueError as e: st.error(str(e))
 if history:
  
  r = history[-1]
  x, y, z = st.columns(3)

  is_uncertain = r['team'] == 'Manual triage'

  display_category = (
      'Uncertain' if is_uncertain else r['category']
  )

  x.metric('Category', display_category)
  y.metric('Priority', r['priority'])
  z.metric('Model score', f"{r['confidence']:.1%}")

  if is_uncertain:
      st.caption(
          f"Raw model prediction: {r['category']} (unconfirmed)"
      )

  st.caption('Model score is not a calibrated probability of correctness.')
  st.info(f"Routing: {r['team']} | {r['mode']}")
  x,y=st.columns(2)
  with x:
   st.subheader('Issue summary');st.write(r['summary']);st.subheader('Draft response');st.write(r['response'])
  with y:
   st.subheader('Approved guidance')
   for step in r['steps']: st.write('• '+step)
  st.warning('Human review required. No actions are executed.');st.download_button('Export draft JSON',json.dumps(r,indent=2),'ticket.json')
with b:
 if history:
  df=pd.DataFrame(history); manual=df.team.eq('Manual triage'); cols=st.columns(4)
  for col,label,value in zip(cols,['Total tickets','Critical','Suggested routing','Manual triage'],[len(df),int(df.priority.eq('Critical').sum()),f'{(~manual).mean():.0%}',int(manual.sum())]): col.metric(label,value)
  x,y=st.columns(2)
  with x:
   st.subheader('Predicted category distribution');st.bar_chart(df.category.value_counts().reindex(sorted(dataset().category.unique()),fill_value=0))
  with y:
   st.subheader('Priority distribution');st.bar_chart(df.priority.value_counts().reindex(['Low','Medium','High','Critical'],fill_value=0))
  st.subheader('Recent tickets');st.dataframe(df[['category','priority','team','confidence','mode']],hide_index=True,use_container_width=True);st.download_button('Export session CSV',df.to_csv(index=False),'session.csv')
 else: st.info('Analyze a ticket to populate real session metrics.')
with c:
 @st.cache_data
 def metrics(): return evaluate()
 m=metrics();st.caption('Synthetic scenario holdout; not production performance. CV uses training scenarios only.')
 x,y,z=st.columns(3);x.metric('Training tickets',m['train_rows']);y.metric('Holdout tickets',m['test_rows']);z.metric('Holdout scenarios',m['test_scenarios'])
 table=pd.DataFrame([{'Model':k,'CV macro F1':v['cv_macro_f1'],'Holdout accuracy':v['accuracy'],'Holdout macro F1':v['report']['macro avg']['f1-score']} for k,v in m['models'].items()]).set_index('Model');st.dataframe(table.style.format('{:.3f}'),use_container_width=True);st.bar_chart(table[['CV macro F1','Holdout macro F1']],stack=False);name=st.selectbox('Inspect model',list(m['models']),index=1);v=m['models'][name];st.subheader('Confusion matrix');st.dataframe(pd.DataFrame(v['confusion_matrix'],index=m['labels'],columns=m['labels']));st.caption('Rows = actual; columns = predicted. Logistic Regression retained for simple probability-based routing; threshold is heuristic.')
