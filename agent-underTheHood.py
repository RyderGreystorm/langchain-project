from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain.messages import HumanMessage, SystemMessage, ToolMessage


MAX_ITERATION = 10
MODEL = "gpt-oss:20b"


# ---- Tools (Creating tools using Langchain tool decorator)
@tool
def get_prodct_price(product: str) -> float:
    """ Look up the price of a product in the catalog """
    print(f"Retriving price of {product}")
    products = {
        "laptop": 1299.99,
        "headphone": 75.12,
        "mouse": 89.50
    }

    return products.get(product,0)


@tool
def apply_discount(price: float, discount_tier: str) -> float:
    """ 
    Apply a discount tier to the price and return the final price.
    Discount Tiers available are bronze, silver, gold
    """
    print(f"Applying a the {discount_tier} discount to item price of {price}")

    discount_percentage = {
        "bronze": 5,
        "silver": 12,
        "gold": 23
    }

    return round(price * (1 - discount_percentage.get(discount_tier,0  / 100), 2))


# -- Agent Loop
def run_agent(question: str) -> str:
    pass

if __name__ == "__main__":
    print("Hi there, agent is online now and kicking off calculations")

    result = run_agent("What is the final prize of a laptop with bronze discount")