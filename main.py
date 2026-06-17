import os
from dotenv import load_dotenv
from tavily import TavilyClient
from groq import Groq

load_dotenv()

system_prompt = """
    You are a senior research analyst.
    Analyze the provided research content and generate a detailed report.
    Use only the information provided in the research content.
    If sources disagree, mention the disagreement.
    Structure the report exactly as follows:
    Research Report

    Topic:

    Key Findings:

    Important Trends:

    Risks:

    Conclusion:
    """

tavily_api_key = os.getenv("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=tavily_api_key)

groq_api_key = os.getenv("GROQ_API_KEY")
groq_client = Groq(api_key=groq_api_key)


topic = input("Enter your topic: ")


def search_web(topic: str):
    """Ask tavily client for user query and returns the result"""
    result = tavily_client.search(topic)
    return result


search_result = search_web(topic)

all_content = []

for item in search_result["results"]:
    all_content.append(item["content"])

combined_content = "\n".join(all_content)


def summarize_content(combined_content: str):

    print("FUNCTION STARTED")

    user_message = f"""
    Analyze the following research content and generate a research report.

    Research Content:

    {combined_content}
    """
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    )
    report = response.choices[0].message.content
    return report


report_result = summarize_content(combined_content)


def save_report(report, topic: str):
    filename = topic.replace(" ", "_") + "_report.txt"
    with open(filename, "w") as file:
        file.write(report)


save_report(report_result, topic)
print(report_result)
