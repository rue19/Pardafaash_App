# debug_tweet_post.py
import tweepy
import config
import traceback

def debug_post():
    try:
        print("Using keys from config.py:")
        print("API_KEY:", bool(getattr(config, "TWITTER_API_KEY", None)))
        print("API_SECRET:", bool(getattr(config, "TWITTER_API_SECRET", None)))
        print("ACCESS_TOKEN:", bool(getattr(config, "TWITTER_ACCESS_TOKEN", None)))
        print("ACCESS_SECRET:", bool(getattr(config, "TWITTER_ACCESS_SECRET", None)))
        print()

        auth = tweepy.OAuth1UserHandler(
            config.TWITTER_API_KEY,
            config.TWITTER_API_SECRET,
            config.TWITTER_ACCESS_TOKEN,
            config.TWITTER_ACCESS_SECRET
        )
        api = tweepy.API(auth, wait_on_rate_limit=True)

        # Verify credentials (this confirms OAuth 1.0a User Context is working)
        print("Verifying credentials via api.verify_credentials() ...")
        me = api.verify_credentials()
        print("verify_credentials() result:", me.screen_name if me else "None")
        print()

        # Attempt to post a small test tweet
        print("Attempting to post a test tweet...")
        resp = api.update_status("Pardafaash test tweet (debug) — if you see this, posting works.")
        print("Tweet posted! id:", getattr(resp, "id_str", resp.id if hasattr(resp, "id") else "unknown"))
        print("Tweet object user:", resp.user.screen_name)
        print("Tweet text:", resp.text)
        print("Tweet URL:", f"https://twitter.com/{resp.user.screen_name}/status/{getattr(resp,'id_str',resp.id)}")
    except Exception as e:
        print("Exception while posting tweet:")
        traceback.print_exc()

if __name__ == "__main__":
    debug_post()
