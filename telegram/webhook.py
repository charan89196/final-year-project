from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8595249576:AAGp0E52UJ_9zQ4x9TVBxT9BVn5NN6PPo6Q"
data = request.json
def getdata():
    @app.route("/webhook", methods=["POST"])
    def webhook():
        
        
        print("Received:", data)
        
        if "message" in data:
            chat_id = data["message"]["chat"]["id"]
            text = data["message"].get("text", "")
            print(f"User said: {text}")
            requests.post(
                f"https://api.telegram.org/bot8595249576:AAGp0E52UJ_9zQ4x9TVBxT9BVn5NN6PPo6Q/sendMessage",
                json={
                    "chat_id": chat_id,
                    "text": f"You said: {text}"
                }
            )
            
        return "OK"
    return(data["message"]["chat"]["id"],data["message"].get("text", ""))

if __name__ == "__main__":
    app.run(port=5000)