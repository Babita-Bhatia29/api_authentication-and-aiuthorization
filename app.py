from flask import Flask,request,jsonify

app= Flask(__name__)


##creating a api key for testing
API_KEY="myapikey"



##middleware/decorator to verify API-KEY

def require_api_key(func):
    def wrapper(*args,**kwargs):
        key= request.headers.get('x-api-key')

        if key and key==API_KEY:
            return func(*args,**kwargs)
        else:
            return jsonify({"ERROR":"Unauthorized Access!"})


    return wrapper


@app.route('/',methods=['GET'])
def login():
    return "LOGIN HERE"


@app.route('/profile',methods=["GET"])
@require_api_key    ##middleware/decorator to verify API-KEY
def profile():
    return "WELCOME TO YOUR PROFILE!"

if __name__=='__main__':
    app.run(debug=True)
