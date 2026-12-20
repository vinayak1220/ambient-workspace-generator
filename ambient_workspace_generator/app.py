from flask import Flask, render_template, request, jsonify
app = Flask(__name__)
PRESETS = {
 'Focus': ('Deep Focus','A calm setup designed for concentration.','#91a9ff',['Keep only essential tabs open.','Try a 25-minute focus session.','Keep water nearby.']),
 'Relax': ('Slow & Steady','A softer atmosphere for reading or taking a break.','#7dd3b0',['Lower screen brightness.','Take a gentle stretch break.','Choose one calm task.']),
 'Creative': ('Creative Flow','A colorful environment for brainstorming and ideas.','#c4a1ff',['Write down three fresh ideas.','Try a brainstorming sprint.','Keep your notes visible.']),
 'Study': ('Study Session','A structured setup for learning and remembering.','#f6c76b',['Set one learning goal.','Use active recall.','Take a short break between topics.'])}
WEATHER={'Rainy':('🌧️','Rain on the window'),'Forest':('🌿','Forest retreat'),'Sunny':('☀️','Sunlit desk'),'Night':('🌙','Quiet night')}
@app.route('/')
def home(): return render_template('index.html')
@app.route('/generate', methods=['POST'])
def generate():
 d=request.get_json(silent=True) or request.form
 mood=d.get('mood','Focus'); weather=d.get('weather','Rainy'); period=d.get('day_period','Evening'); sound=d.get('sound','Soft piano')
 if mood not in PRESETS: mood='Focus'
 if weather not in WEATHER: weather='Rainy'
 if period not in ['Morning','Afternoon','Evening','Night']: period='Evening'
 if sound not in ['None','Soft piano','Lo-fi','Nature sounds']: sound='Soft piano'
 title,description,accent,tips=PRESETS[mood]
 lighting={'Morning':'Fresh natural daylight','Afternoon':'Balanced bright light','Evening':'Warm golden-hour glow','Night':'Dim, gentle desk lighting'}[period]
 icon,label=WEATHER[weather]
 return jsonify(mood=mood,title=title,description=description,accent=accent,tips=tips,weather=weather,weather_icon=icon,weather_label=label,lighting=lighting,sound=sound,day_period=period)
@app.route('/health')
def health(): return jsonify(status='ok')
if __name__=='__main__': app.run(debug=True)
