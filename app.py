
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def calculate_order_logic(
    item_name: str,
    unit_price: float,
    quantity: int,
    coupon: str | None = None,
    express_delivery: bool = False,
) -> dict:
    # ১. বিশুদ্ধ Python লজিক (কোনো AI নেই, ১০০% নির্ভুল হিসাব)
    subtotal = unit_price * quantity

    discount_rate = 0.0
    if coupon == "SAVE20" and subtotal >= 100:
        discount_rate = 0.20
    elif coupon == "SAVE10" or quantity >= 5:
        discount_rate = 0.10

    discount_amount = round(subtotal * discount_rate, 2)
    after_discount = subtotal - discount_amount

    if express_delivery:
        shipping_fee = 15.0
    elif after_discount >= 150:
        shipping_fee = 0.0
    else:
        shipping_fee = 5.0

    final_total = round(after_discount + shipping_fee, 2)

    return {
        "item_name": item_name,
        "subtotal": subtotal,
        "discount_percent": int(discount_rate * 100),
        "discount_amount": discount_amount,
        "shipping_fee": shipping_fee,
        "final_total": final_total,
    }


def generate_customer_note(summary_data: dict) -> str:
    # ২. LangChain দিয়ে শুধু হিসাবের ওপর ভিত্তি করে কাস্টমার নোট তৈরি
    llm = ChatOpenAI(
        model="openai/gpt-4o-mini",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0.2,
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful store assistant. Write a short 2-sentence order summary using ONLY the provided numbers.",
        ),
        (
            "user",
            "Item: {item_name}, Subtotal: ${subtotal}, Discount: {discount_percent}% (-${discount_amount}), Shipping: ${shipping_fee}, Final Total: ${final_total}.",
        ),
    ])

    chain = prompt | llm
    result = chain.invoke(summary_data)
    return result.content


if __name__ == "__main__":
    logic_result = calculate_order_logic(
        item_name="Mechanical Keyboard",
        unit_price=80,
        quantity=2,
        coupon="SAVE20",
        express_delivery=False,
    )

    ai_note = generate_customer_note(logic_result)

    print("Logic Calculation:", logic_result)
    print("\nCustomer Summary:\n", ai_note)