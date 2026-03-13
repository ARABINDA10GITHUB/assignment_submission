# Personal Care Product Chatbot

An AI-powered chatbot that helps users discover beauty products, answer skincare questions, and handle support queries like returns or exchanges.

The chatbot uses a local lipstick dataset for recommendations and a Large Language Model for general beauty advice.

---

## Features

* AI-powered chatbot using **Groq LLM (Llama 3.1)**
* Product recommendations from a local dataset (`myntra_lipsticks.csv`)
* Web chat interface using HTML
* Customer support routing for return / exchange queries
* Conversation logging using PostgreSQL
* Simple web backend using Flask

---

## Project Structure

```
personal_care_chatbot
│
├── app.py
├── chatbot.py
├── database.py
├── scraper.py
├── requirements.txt
├── myntra_lipsticks.csv
│
├── templates
│   └── index.html
│
└── README.md
```

---

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2. Configure PostgreSQL

Create the database and table:

```sql
CREATE DATABASE chatbot_db;

\c chatbot_db

CREATE TABLE conversations (
    id SERIAL PRIMARY KEY,
    user_query TEXT,
    bot_response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Update database credentials in `database.py` if necessary.

---

### 3. Set Groq API Key

In `chatbot.py`, add your API key:

```python
client = Groq(api_key="YOUR_GROQ_API_KEY")
```

---

## Running the Chatbot

Start the Flask server:

```bash
python app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

Open this URL in your browser to access the chatbot UI.

---

## Example Queries

Try these in the chat interface:

```
lakme
matte lipstick
benefits of lipstick
return policy
best lipstick
```

The chatbot will:

* Recommend products from the dataset
* Answer beauty-related questions using AI
* Redirect support queries to customer service

---

## API Example (Optional)

You can also test using curl:

```bash
curl -X POST http://localhost:5000/chat \
-H "Content-Type: application/json" \
-d '{"message": "Tell me about matte lipstick"}'
```

---

## Running the Scraper

To collect lipstick product data:

```bash
python scraper.py
```

This generates:

```
myntra_lipsticks.csv
```

containing scraped product information.

---

## Technologies Used

* Python
* Flask
* Pandas
* PostgreSQL
* Groq LLM
* HTML / JavaScript

---

## Future Improvements

* Smart product recommendation (price filtering)
* Sentiment analysis for user feedback
* Improved UI with modern chat design
* Support for more beauty categories

---
## To check the output 
```bash
function chat($msg) {
    (Invoke-RestMethod -Uri "http://localhost:5000/chat" `
    -Method Post `
    -ContentType "application/json" `
    -Body "{`"message`":`"$msg`"}").response
}

after that you can only write .....
chat "return policy"
chat "lakme"
chat "lakme matte" in this way in terminal

Output will be like : 
For offers, returns, or exchanges please contact customer support at 1800-XXX-XXXX.
Lakme - 9 to 5 Primer + Matte Lip Color (Shade: MR1 Crimson Call, Finish: Matte, Price: 350 INR, Rating: 4.2)
MAC - Retro Matte Lipstick (Shade: Ruby Woo, Finish: Matte, Price: 1950 INR, Rating: 4.7)
Kay Beauty - Matte Action Lipstick (Shade: 06 Romance, Finish: Matte, Price: 699 INR, Rating: 4.5)
Plum - Matte In Heaven Liquid Lipstick (Shade: 020 Flirting With Pink, Finish: Liquid Matte, Price: 449 INR, Rating: 4.4)
NYX Professional Makeup - Soft Matte Lip Cream (Shade: Amsterdam, Finish: Matte Cream, Price: 625 INR, Rating: 4.4)
Rimmel London - Kate Lasting Finish Matte Lipstick (Shade: 01 Vintage Pink, Finish: Matte, Price: 549 INR, Rating: 4.3)

## Author
Arabinda Mahata
