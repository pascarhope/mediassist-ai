
import re

from healthcare.models import HealthArticle


STOP_WORDS = {
    "what", "when", "where", "which", "who",
    "how", "why", "the", "and", "for", "are",
    "is", "was", "were", "can", "could", "should",
    "would", "you", "your", "with", "from", "about",
    "does", "did", "do", "tell", "me", "please"
}


def extract_keywords(question):
    """
    Extract useful words from a user's question.
    """

    words = re.findall(
        r"\b[a-zA-Z]{3,}\b",
        question.lower()
    )

    keywords = set(words) - STOP_WORDS

    return keywords


def find_relevant_articles(question, limit=5):
    """
    Find healthcare articles that match the question.
    """

    keywords = extract_keywords(question)

    if not keywords:
        return []

    articles = HealthArticle.objects.select_related(
        "category"
    ).all()

    scored_articles = []

    for article in articles:

        article_text = (
            f"{article.title} "
            f"{article.content} "
            f"{article.category.name}"
        ).lower()

        article_words = set(
            re.findall(r"\b[a-zA-Z]{3,}\b", article_text)
        )

        matching_words = keywords.intersection(article_words)

        score = len(matching_words)

        if score > 0:
            scored_articles.append((score, article))

    # Put the most relevant articles first.
    scored_articles.sort(
        key=lambda item: item[0],
        reverse=True
    )

    results = []

    for score, article in scored_articles[:limit]:
        results.append({
            "id": article.id,
            "title": article.title,
            "category": article.category.name,
            "content": article.content,
            "source_url": article.source_url,
            "relevance_score": score
        })

    return results
