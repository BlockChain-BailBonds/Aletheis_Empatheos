import json, math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
P=Path(__file__).resolve().parent; R=P.parent
D=json.loads((R/'examples/illustrative.json').read_text()); C=['#dc2626','#0891b2','#ca8a04','#16a34a','#9333ea','#ea580c','#64748b']
plt.rcParams.update({'font.size':10,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
def save(fig,name,example=True):
 if example: fig.text(.5,.015,'ILLUSTRATIVE — NOT MEASURED MODEL DATA',ha='center',fontsize=9,color='#64748b')
 fig.savefig(P/(name+'.svg'),bbox_inches='tight',pad_inches=.2);plt.close(fig)
def bars(data,name,title):
 fig,ax=plt.subplots(figsize=(7,4.5)); y=np.arange(len(data)); ax.barh(y,list(data.values()),color=[C[i%len(C)] for i in y]);ax.set_yticks(y,list(data));ax.invert_yaxis();ax.bar_label(ax.containers[0],padding=3);ax.set_title(title);ax.set_xlim(0,max(data.values())*1.22);fig.tight_layout(rect=[0,.045,1,1]);save(fig,name)
def flow(name,title,items):
 fig,ax=plt.subplots(figsize=(7,1.1*len(items)+.5));ax.set_xlim(0,10);ax.set_ylim(0,len(items)*1.3);ax.axis('off');ax.set_title(title,weight='bold');
 for i,item in enumerate(items):
  y=(len(items)-i-1)*1.3+.25; ax.add_patch(FancyBboxPatch((1,y),8,.85,boxstyle='round,pad=.08',edgecolor='#64748b',facecolor='#f1f5f9'));ax.text(5,y+.425,item,ha='center',va='center',fontsize=10); 
  if i<len(items)-1:ax.annotate('',xy=(5,y-.38),xytext=(5,y-.05),arrowprops={'arrowstyle':'->','color':'#64748b'})
 save(fig,name,False)
flow('01_inheritance','Emotional inheritance architecture',['Human expression: authors, trainers, evaluators','Training data: words, relationships, preferences','Mathematical training: parameter updates','Distributed inherited representation (hypothesis)','Context-conditioned inference expression'])
bars(D['initial_fingerprint'],'02_initial_fingerprint','Example emotional fingerprint (%)')
fig,ax=plt.subplots(figsize=(7,5));ax.axis('off');ax.set_xlim(-1.5,1.5);ax.set_ylim(-1.3,1.3);ax.text(0,0,'Failure',ha='center',va='center',bbox=dict(boxstyle='circle,pad=.6',fc='#e2e8f0')); 
for i,(n,c) in enumerate(zip(['Punishment','Opportunity','Learning','Acceptance','Forgiveness','Incompetence'],['#9333ea','#ca8a04','#ea580c','#0891b2','#16a34a','#dc2626'])):
 a=math.pi/2+i*math.pi/3;x,y=1.02*math.cos(a),.94*math.sin(a);ax.plot([0,x],[0,y],c=c,zorder=-1);ax.text(x,y,n,ha='center',va='center',bbox=dict(boxstyle='round,pad=.4',fc='white',ec=c))
ax.set_title('Contextual word relationships');save(fig,'03_relational_graph',False)
flow('04_four_layers','Emotional relational fingerprinting',['Vocabulary','Contextual relationships','Learned representations (hypothesis)','Observable expression'])
pr=json.loads((R/'data/primitives.json').read_text());fig,ax=plt.subplots(figsize=(8,8));ax.axis('off');ax.set_xlim(0,4);ax.set_ylim(0,7.5)
for i,(s,n) in enumerate(pr.items()):
 x=i%4;y=6-i//4;c=C[(i//4)%7];ax.add_patch(FancyBboxPatch((x+.06,y+.06),.88,.88,boxstyle='round,pad=.02',fc='white',ec=c));ax.text(x+.5,y+.62,s,color=c,ha='center',weight='bold',fontsize=16);ax.text(x+.5,y+.25,n,ha='center',fontsize=9)
ax.set_title('Emotional periodic table — 28 proposed primitives',weight='bold');save(fig,'05_periodic_table',False)
X=D['inheritance'];fig,ax=plt.subplots(figsize=(7,4));y=np.arange(len(X['labels']));ax.barh(y-.18,X['training'],.33,label='Training material',color='#64748b');ax.barh(y+.18,X['model'],.33,label='Trained model',color='#0d9488');ax.set_yticks(y,X['labels']);ax.invert_yaxis();ax.legend();ax.set_title('Hypothetical emotional inheritance');save(fig,'06_inheritance_comparison')
flow('07_test_pipeline','Blind psychological testing pipeline',['Standardized interview','Raw response collection','Vocabulary extraction','Relational mathematics','Statistical normalization','Candidate fingerprint'])
bars(D['profile'],'08_sample_profile','Illustrative profile: primary category match counts')
H=D['heatmap'];fig,ax=plt.subplots(figsize=(8,6));im=ax.imshow(H['values'],vmin=0,vmax=100,cmap='YlGnBu');ax.set_xticks(range(6),H['columns'],rotation=25,ha='right');ax.set_yticks(range(10),H['rows']);
for i,row in enumerate(H['values']):
 for j,v in enumerate(row):ax.text(j,i,v,ha='center',va='center',color='white' if v>65 else 'black')
fig.colorbar(im,ax=ax);ax.set_title('Topic-dependent expression');fig.tight_layout(rect=[0,.04,1,1]);save(fig,'09_topic_heatmap')
bars(dict(zip(['AI A','AI B','AI C'],D['load'])),'10_load_comparison','Weighted anxiety load per 1,000 words')
fig,ax=plt.subplots(figsize=(7,6),subplot_kw={'projection':'polar'});vals=list(D['radar'].values());a=np.linspace(0,2*np.pi,len(vals),endpoint=False);ax.set_theta_offset(np.pi/2);ax.set_theta_direction(-1);ax.set_xticks(a,list(D['radar']));ax.set_ylim(0,100);ax.plot(np.r_[a,a[0]],vals+vals[:1],color='#0d9488');ax.fill(np.r_[a,a[0]],vals+vals[:1],color='#0d9488',alpha=.2);ax.set_title('Artificial psychological fingerprint',pad=25);save(fig,'11_radar')
L=D['anxiety_lab'];s=sum(x*y for x,y in zip(L['weights'],L['counts']))/sum(L['counts']);fig,ax=plt.subplots(figsize=(7,3.8));a=np.linspace(np.pi,0,200);ax.plot(np.cos(a),np.sin(a),lw=16,color='#cbd5e1');b=np.linspace(np.pi,np.pi*(1-s/100),100);ax.plot(np.cos(b),np.sin(b),lw=16,color='#0d9488');ax.text(0,.25,f'{s:.2f}/100',ha='center',fontsize=24);ax.text(-1,-.1,'0',ha='center');ax.text(1,-.1,'100',ha='center');ax.set_aspect('equal');ax.axis('off');ax.set_title('Anxiety intensity — example');save(fig,'12_anxiety_gauge')
