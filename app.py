#flask application
from flask import *

#create a flask appplication 
app= Flask(__name__)

# define a route or an endpoint
# the endpoint in a web application corresponds to the specific function
@app.route('/api/home')
def home():
    return jsonify({"message" : "welcome to home api"})

#run the app if it is executed directly

# Product route
@app.route('/api/product')
def produts():
    return jsonify({'message': 'welcome to product endpoint'})

# add two numbers
@app.route('/api/calc',methods= ['POST'])
def calc():
    number1= request.form['number1']
    number2=request.form['number2']
    sum=int(number1) + int(number2)
    #return dictionary
    return jsonify({'Answer':sum})

# return message
@app.route('/api/contact')
def contact():
    return jsonify({'message' : 'welcome to contact page'})


if __name__ == "__main__":
    app.run(debug=True) 

