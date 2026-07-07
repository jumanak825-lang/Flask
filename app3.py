#this shows Flask uses Jinja2 template by rendering dock.html extrernally
from flask import Flask
from flask import render_template
app=Flask(__name__)
@app.route('/',methods=['GET','POST'])
def hello_world():
    return render_template('get_details.html')
if __name__=="__main__":
    app.debug=True
    app.run()