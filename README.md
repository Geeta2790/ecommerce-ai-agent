# E-commerce AI Agent

A customer support AI agent for an e-commerce store. It uses a local open-source LLM (Qwen 2.5 1.5B Instruct) with tool-calling to answer customer queries about orders, product stock, and delivery dates — pulling real data from a SQLite database instead of hallucinating answers.

## What it does

The agent handles three types of customer questions:

| Tool | What it does | Example query |
|---|---|---|
| `get_order_status` | Looks up the status of an order | "What's the status of ORD101?" |
| `check_product_stock` | Checks product availability | "Do you have iPhones in stock?" |
| `get_delivery_date` | Returns the scheduled delivery date | "When will ORD103 be delivered?" |

## How it works

1. User sends a query to the agent
2. The LLM decides which tool to call based on the query
3. The selected tool runs against the SQLite database
4. The LLM receives the real result and generates a natural-language response to the customer

## Tech stack

- **LLM:** Qwen 2.5 1.5B Instruct (runs locally via `transformers`)
- **Database:** SQLite via SQLAlchemy ORM
- **Compute:** Apple Silicon (MPS) with CPU fallback

## Project structure

```
ecommerce-ai-agent/
├── agent.py           # Main agent loop (tool selection + execution)
├── llm.py             # LLM loading and inference
├── tools.py           # Business logic for each tool
├── tool_schemas.py    # JSON tool definitions passed to the LLM
├── models.py          # SQLAlchemy models (Order, Product, Delivery)
├── database.py        # SQLite connection setup
├── seed_data.py       # Inserts sample data into the database
└── .env               # API keys / config (not committed)
```

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/Geeta2790/ecommerce-ai-agent.git
cd ecommerce-ai-agent
```

### 2. Create a virtual environment and install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install torch transformers sqlalchemy python-dotenv
```

### 3. Seed the sample database
```bash
python seed_data.py
```

This creates `ecommerce.db` and inserts sample orders (ORD101, ORD102, ORD103), products (iphone, laptop, headphones), and delivery dates.

### 4. Run the agent
```bash
python agent.py
```

You'll be prompted with `Customer:` — type your query and the agent will respond.

## Example session

```
Customer: What's the status of ORD101?
Agent: Your order ORD101 has been shipped.

Customer: Do you have laptops in stock?
Agent: Sorry, laptops are currently out of stock.

Customer: When will ORD103 be delivered?
Agent: ORD103 is scheduled for delivery on 2026-12-02.
```

## Notes

- The model downloads automatically on first run (~3 GB from Hugging Face).
- First launch takes longer due to the model loading into memory.
- The agent is restricted to one tool call per request to keep responses predictable.
