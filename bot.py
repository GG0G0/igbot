from google import genai
from instagrapi import Client
import time
import random

# بيانات الحساب ومفتاح الـ API مباشرة
IG_USERNAME = "astralia1212"
IG_PASSWORD = "hh1234554321"
GEMINI_API_KEY = "AQ.Ab8RN6JJPeS617fBLS1wgGTtjPlJbltsimis-ox1_3Qtb35k1w"

# إعداد Gemini
client_ai = genai.Client(api_key=GEMINI_API_KEY)

def get_explore_hashtags(topic="general"):
    prompt = f'Give me one popular single-word Instagram hashtag related to "{topic}". Just return the hashtag without # symbol.'
    try:
        response = client_ai.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        tag = response.text.strip().replace("#", "").split()[0]
        return tag if tag else "explore"
    except Exception as e:
        print(f"Gemini error: {e}")
        return "explore"

def browse_and_view_commenter_stories(max_commenters=10):
    cl = Client()
    cl.login(IG_USERNAME, IG_PASSWORD)
    print("تم تسجيل الدخول بنجاح.")

    while True:
        tag = get_explore_hashtags()
        print(f"تصفح الهاشتاج: #{tag}...")
        try:
            medias = cl.hashtag_medias_recent(tag, amount=5)
        except Exception as e:
            print(f"خطأ في جلب المنشورات: {e}")
            time.sleep(60)
            continue

        seen_users = set()

        for media in medias:
            if len(seen_users) >= max_commenters:
                break
            print(f"فحص المنشور: {media.id}")
            try:
                comments = cl.media_comments(media.id, amount=20)
            except Exception as e:
                print(f"خطأ في جلب التعليقات: {e}")
                continue

            for comment in comments:
                if len(seen_users) >= max_commenters:
                    break
                user_id = comment.user.pk
                username = comment.user.username

                if user_id in seen_users:
                    continue

                seen_users.add(user_id)

                try:
                    stories = cl.user_stories(user_id)
                    if stories:
                        for story in stories:
                            cl.story_seen(story.id)
                        print(f"تمت مشاهدة ستوريات @{username}")
                    else:
                        print(f"لا توجد ستوريات نشطة لـ @{username}")
                except Exception as e:
                    print(f"خطأ في مشاهدة ستوريات @{username}: {e}")

                time.sleep(random.uniform(2, 5))

        print("انتظار الدورة القادمة...")
        time.sleep(300)

if __name__ == "__main__":
    browse_and_view_commenter_stories(max_commenters=10)
