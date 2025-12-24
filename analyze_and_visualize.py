import sys
import json
from collections import Counter
from textblob import TextBlob
from youtube_comment_downloader import YoutubeCommentDownloader
import matplotlib.pyplot as plt

def fetch_comments(video_url, max_comments=200):
    """Fetch comments from YouTube video."""
    downloader = YoutubeCommentDownloader()
    comments = []
    try:
        for comment in downloader.get_comments_from_url(video_url, sort_by=0):
            comments.append(comment["text"])
            if len(comments) >= max_comments:
                break
    except Exception as e:
        print(f"❌ Error fetching comments: {e}")
    return comments

def analyze_comments(comments):
    """Run sentiment analysis on comments."""
    analysis = []
    for text in comments:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        if polarity > 0:
            sentiment = "Positive"
        elif polarity < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        analysis.append({"text": text, "polarity": polarity, "sentiment": sentiment})
    return analysis

def save_results(analysis, filename="analysis.json"):
    """Save analysis results to JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"analysis": analysis}, f, indent=2, ensure_ascii=False)
    print(f"✅ Results saved to {filename}")

def visualize(analysis):
    """Create sentiment pie and bar charts."""
    sentiments = [item["sentiment"] for item in analysis]
    counts = Counter(sentiments)

    # Pie chart
    plt.figure(figsize=(6, 6))
    plt.pie(counts.values(), labels=counts.keys(), autopct='%1.1f%%', startangle=90)
    plt.title("Sentiment Distribution (Pie Chart)")
    plt.savefig("sentiment_pie.png")
    plt.close()

    # Bar chart
    plt.figure(figsize=(6, 4))
    plt.bar(counts.keys(), counts.values(), color=["green", "red", "gray"])
    plt.title("Sentiment Distribution (Bar Chart)")
    plt.xlabel("Sentiment")
    plt.ylabel("Count")
    plt.savefig("sentiment_bar.png")
    plt.close()

    print("✅ Charts saved: sentiment_pie.png and sentiment_bar.png")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚠️ Please provide a YouTube video link.")
        print("Usage: python analyze_and_visualize.py <YouTube_URL>")
        sys.exit(1)

    video_url = sys.argv[1]
    print(f"🎥 Analyzing video: {video_url}")

    comments = fetch_comments(video_url, max_comments=200)
    if not comments:
        print("❌ No comments fetched.")
        sys.exit(1)

    analysis = analyze_comments(comments)
    save_results(analysis)
    visualize(analysis)
    print("🎉 Done!")
