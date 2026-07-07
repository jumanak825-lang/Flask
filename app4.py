#By defaault,flask only allows GET method to be used. To use POST method, we need to explicitly mention it in the route decorator.
from flask import Flask, request
from flask import render_template
app=Flask(__name__)
@app.route('/',methods=['GET','POST']) #route decorator 
def hello_world():
    if request.method=='GET':
        return render_template('get_details.html')
    elif request.method=='POST':
        username=request.form["name"]
        return render_template('display_details.html',display_name=username)
    else:
        print("Error Check")
if __name__=="__main__":
    app.debug=True
    app.run(port=5001)