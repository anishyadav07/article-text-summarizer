"""
Internship Project:
NLP-Based Article Summarization Tool
Final Optimized Version
"""

import re
from collections import Counter

def sentence_tokenize(text):
    return re.split(r'(?<=[.!?])\s+', text.strip())

def word_tokenize(text):
    return re.findall(r'\b\w+\b', text.lower())

def summarize_text(text, ratio=0.5):

    sentences = sentence_tokenize(text)
    words = word_tokenize(text)

    stopwords = {
        'the','is','in','and','to','of','a','that','it','on','for',
        'with','as','was','are','by','an','be','this','which','or'
    }

    filtered_words = [w for w in words if w not in stopwords]
    word_freq = Counter(filtered_words)

    sentence_scores = {}
    for sentence in sentences:
        score = 0
        for word in word_tokenize(sentence):
            if word in word_freq:
                score += word_freq[word]

        # Boost application-related sentences
        if any(k in sentence.lower() for k in ['used', 'application', 'healthcare', 'finance', 'education']):
            score += 5

        sentence_scores[sentence] = score

    summary_length = max(3, int(len(sentences) * ratio))

    # Always include first sentence
    selected = [sentences[0]]

    ranked = sorted(sentence_scores, key=sentence_scores.get, reverse=True)
    for s in ranked:
        if s not in selected and len(selected) < summary_length:
            selected.append(s)

    summary = ' '.join([s for s in sentences if s in selected])
    return summary


# -------- RUN --------

if __name__ == "__main__":

    article_text = """
    Artificial Intelligence is a rapidly growing field of computer science.
    It focuses on developing intelligent machines capable of performing
    tasks that require human intelligence. AI is widely used in healthcare,
    finance, education, and autonomous vehicles. Despite its advantages,
    ethical issues such as bias and data privacy remain significant concerns.
    """

    print("\nINPUT ARTICLE:\n")
    print(article_text)

    print("\nGENERATED SUMMARY:\n")
    print(summarize_text(article_text))
