import datetime

class SentimentSpy:
    def __init__(self):
        self.history = []
        self.stats = {"positive": 0, "negative": 0, "neutral": 0}

        # Simple word lists for sentiment detection
        self.positive_words = [
            "good", "great", "happy", "love", "excellent", "awesome",
            "fantastic", "nice", "amazing", "cool", "wonderful"
        ]

        self.negative_words = [
            "bad", "sad", "hate", "terrible", "awful", "horrible",
            "angry", "worst", "pain", "annoying", "disappointing"
        ]

    def analyze_sentiment(self, text):
        text = text.lower()
        pos_score = sum(word in text for word in self.positive_words)
        neg_score = sum(word in text for word in self.negative_words)

        if pos_score > neg_score:
            sentiment = "positive"
        elif neg_score > pos_score:
            sentiment = "negative"
        else:
            sentiment = "neutral"

        self.stats[sentiment] += 1
        return sentiment

    def add_to_history(self, text, sentiment):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.history.append({
            "time": timestamp,
            "text": text,
            "sentiment": sentiment
        })

    def show_stats(self):
        total = sum(self.stats.values())
        print("\n📊 Sentiment Statistics:")
        for key, value in self.stats.items():
            percent = (value / total * 100) if total > 0 else 0
            print(f"{key.capitalize()}: {value} ({percent:.1f}%)")
        print()

    def show_history(self):
        print("\n📜 Conversation History:")
        if not self.history:
            print("No conversations yet.")
        else:
            for entry in self.history:
                print(f"[{entry['time']}] {entry['text']} → {entry['sentiment']}")
        print()

    def reset_data(self):
        self.history.clear()
        self.stats = {"positive": 0, "negative": 0, "neutral": 0}
        print("\n🔄 Data has been reset.\n")

    def generate_report(self):
        print("\n🕵️ MISSION REPORT")
        print("=" * 40)

        total = sum(self.stats.values())
        print(f"Total Messages Analyzed: {total}")

        for key, value in self.stats.items():
            percent = (value / total * 100) if total > 0 else 0
            print(f"{key.capitalize()}: {value} ({percent:.1f}%)")

        print("\nDetailed Logs:")
        for entry in self.history:
            print(f"[{entry['time']}] {entry['text']} → {entry['sentiment']}")

        print("=" * 40)
        print("End of Report.\n")

def run_chatbot():
    bot = SentimentSpy()

    print("🕵️ Welcome Agent! Sentiment Spy Activated.")
    print("Type your message and I will analyze the sentiment.")
    print("Commands: stats, history, reset, report, exit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            bot.generate_report()
            print("👋 Exiting Sentiment Spy. Goodbye!")
            break

        elif user_input.lower() == "stats":
            bot.show_stats()

        elif user_input.lower() == "history":
            bot.show_history()

        elif user_input.lower() == "reset":
            bot.reset_data()

        elif user_input.lower() == "report":
            bot.generate_report()

        else:
            sentiment = bot.analyze_sentiment(user_input)
            bot.add_to_history(user_input, sentiment)
            print(f"🤖 Sentiment Detected: {sentiment}\n")

if __name__ == "__main__":
    run_chatbot()