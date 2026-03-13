import pandas as pd
from groq import Groq
from database import log_conversation

# Load dataset
data = pd.read_csv("myntra_lipsticks.csv")

# Initialize Groq client
client = Groq(api_key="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")


def chatbot_response(user_query):

    query = user_query.lower()

    # Support queries
    support_keywords = ["return", "exchange", "offer", "refund", "policy"]

    if any(word in query for word in support_keywords):
        response = "For offers, returns, or exchanges please contact customer support at 1800-XXX-XXXX."
        log_conversation(user_query, response)
        return response


    # Informational queries (handled by LLM)
    info_keywords = ["benefits", "how", "what", "why", "tips", "guide", "apply"]

    if any(word in query for word in info_keywords):

        try:

            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                max_tokens=120,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a beauty and personal care assistant. "
                            "Answer in 5-6 short bullet points only. "
                            "Each bullet must be one short sentence."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_query
                    }
                ]
            )

            response = completion.choices[0].message.content

        except Exception as e:

            print("Groq Error:", e)
            response = "Sorry, I am unable to fetch an answer right now."

        log_conversation(user_query, response)
        return response


    # Product search from dataset
    query_words = query.split()

    results = data[
        data["brand"].astype(str).str.lower().apply(lambda x: any(w in x for w in query_words)) |
        data["name"].astype(str).str.lower().apply(lambda x: any(w in x for w in query_words)) |
        data["full_name"].astype(str).str.lower().apply(lambda x: any(w in x for w in query_words))
    ]

    if not results.empty:

        results = results.sort_values(by="rating", ascending=False).head(5)

        products = []

        for _, row in results.iterrows():

            product = (
                f"{row['brand']} - {row['name']} "
                f"(Shade: {row.get('shade','N/A')}, "
                f"Finish: {row.get('finish','N/A')}, "
                f"Price: {row.get('price (INR)','N/A')} INR, "
                f"Rating: {row.get('rating','N/A')})"
            )

            products.append(product)

        response = "\n\n".join(products)

        log_conversation(user_query, response)

        return response


    # Fallback LLM response
    try:

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            max_tokens=120,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a beauty and personal care assistant. "
                        "Answer briefly in 5-6 bullet points."
                    )
                },
                {
                    "role": "user",
                    "content": user_query
                }
            ]
        )

        response = completion.choices[0].message.content

    except Exception as e:

        print("Groq Error:", e)
        response = "Sorry, I am unable to fetch an answer right now."

    log_conversation(user_query, response)

    return response