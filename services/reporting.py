import tweepy
import config

def report_to_twitter(content_id: str, reason: str, region: str):
    try:
        auth = tweepy.OAuth1UserHandler(
            config.TWITTER_API_KEY,
            config.TWITTER_API_SECRET,
            config.TWITTER_ACCESS_TOKEN,
            config.TWITTER_ACCESS_SECRET
        )
        api = tweepy.API(auth)

        tweet_text = (
            f"🚨 Deepfake Alert!\n"
            f"Content ID: {content_id}\n"
            f"Reason: {reason}\n"
            f"Region: {region}\n"
            f"#Deepfake #CyberSecurity"
        )

resp = api.update_status(status=tweet_text)

        tweet_id = resp.id_str            # string ID
        screen_name = resp.user.screen_name

        tweet_url = f"https://twitter.com/{screen_name}/status/{tweet_id}"

        # Optionally log it to a file for later auditing
        with open("posted_tweets.log", "a", encoding="utf-8") as f:
            f.write(f"{tweet_id}\t{screen_name}\t{content_id}\n")

        return {"status": "success", "tweet_id": tweet_id, "tweet_url": tweet_url}

    except Exception as e:
        return {"status": "error", "message": str(e)}        