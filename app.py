from flask import Flask,request,render_template_string
from sklearn.ensemble import RandomForestClassifier

app=Flask(__name__)
X=[[4,5,8,0],[5,4,7,10],[6,3,6,20],[7,2,5,30],[8,1,3,40]]
y=['Poor','Poor','Average','Good','Good']
m=RandomForestClassifier().fit(X,y)

html='''<html><head><title>My Project</title>
<style>
body{margin:0;font-family:Arial;background:linear-gradient(120deg,#4facfe,#00f2fe);display:flex;justify-content:center;align-items:center;height:100vh}
.box{background:#fff;padding:25px;border-radius:15px;box-shadow:0 8px 20px rgba(0,0,0,.3);text-align:center;width:280px}
input{width:90%;margin:6px;padding:8px;border-radius:5px;border:1px solid #ccc}
button{width:95%;padding:10px;background:#4facfe;color:#fff;border:none;border-radius:5px}
h2{color:#333}
</style></head><body>
<div class=box><h2>Sleep Analyzer</h2>
<form method=post>
<input name=a placeholder="Sleep Hours" required>
<input name=b placeholder="Screen Time" required>
<input name=c placeholder="Stress level" required>
<input name=d placeholder="Exercise minute" required>
<button>Predict</button></form>
{% if r %}<h3 style="color:{% if r=='Good'%}green{% elif r=='Average'%}orange{% else %}red{% endif %}">{{r}}</h3>
<p>{{t}}</p>{% endif %}</div></body></html>'''

@app.route('/',methods=['GET','POST'])
def home():
    r=t=None
    if request.method=='POST':
        a,b,c,d=map(float,[request.form[x] for x in 'abcd'])
        r=m.predict([[a,b,c,d]])[0]
        t="Improve habits" if r!="Good" else "Excellent routine"
    return render_template_string(html,r=r,t=t)

app.run(debug=True)