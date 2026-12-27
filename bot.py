from instagrapi import Client
import google.generativeai as genai

# إعداد Gemini
genai.configure(api_key="AQ.Ab8RN6JJPeS617fBLS1wgGTtjPlJbltsimis-ox1_3Qtb35k1w")
model = genai.GenerativeModel('gemini-pro')

# إعداد Instagram
client = Client()
client.login("astralia1212", "hh1234554321")

# دالة لتوليد الرد الذكي
def ai_reply(prompt):
    response = model.generate_content(prompt)
    return response.text

# الرد التلقائي على التعليقات والرسائل
def process_comments():
    media_id = client.user_feed(client.user_id)[0].id
    comments = client.media_comments(media_id)
    for comment in comments[:3]:
        if comment.user.pk != client.user_id:
            reply = ai_reply(f"الرد على: {comment.text}")
            client.media_comment_reply(media_id, comment_id=comment.id, text=reply)

while True:
    process_comments()
    import time
    time.sleep(60)
