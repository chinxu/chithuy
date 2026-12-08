import json,subprocess
subprocess.run(['python3','content.py'],check=True,capture_output=True)
d=open('content.json').read()
js=''.join(open(f).read() for f in ['a_core.js','b_engine.js','c_student.js','d_teacher.js','e_app.js']).replace('__DATA__',d)
extra='<style>@media(min-width:901px){.top #logout2{display:none}}</style>'
html=open('1_head.html').read()+open('2_body.html').read()+open('3_views.css.html').read()+extra+'<script>\n'+js+'\n</script>\n</body></html>\n'
open('index.html','w').write(html);print(len(html))
