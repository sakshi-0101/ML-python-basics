
from flask import Flask

'''
it creates an instance of the flask class,
which will be your WSGI(web server gateway interface) application
'''
app=Flask(__name__)

@app.route("/")
def welcome():
    return "welcome to this flask course.this should be an amazing course"

@app.route("/index",methods=['Get'])
def index():
    return "welcome to index"
@app.route('/form',methods=['Get','Post'])
def form():
    if request.method=='Post':
        pass
    return render_template

if __name__=="__main__":
    app.run(debug=True)

