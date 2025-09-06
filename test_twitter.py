from services.reporting import report_to_twitter

if __name__ == "__main__":
    # Try sending a test tweet
    report_to_twitter("test_content_001", "Testing Pardafaash tweet 🚨", "india")
