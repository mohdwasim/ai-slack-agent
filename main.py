import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))
agent = ChatGroq(
    model=os.environ.get("GROQ_MODEL"),
    api_key=os.environ.get("GROQ_API_KEY"),
    temperature=0,
)

@app.event("message")
def handle_message_events(body, logger):
    """Handle general message events."""
    logger.info(body)


@app.event("app_mention")
def message_hello(body, say):
    event = body["event"]
    message = event["text"]
    thread_ts = event.get("thread_ts", event["ts"])

    # Pass the message string directly
    response = agent.invoke(message)
    text = response.content if hasattr(response, "content") else str(response)

    say(text=text, thread_ts=thread_ts)

# Start your app
if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()