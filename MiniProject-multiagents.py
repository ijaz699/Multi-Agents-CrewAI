# MiniProject-multiagents.py

from crewai import Agent, Task, Crew, Process # pyright: ignore[reportMissingImports]
from crewai.llm import LLM # pyright: ignore[reportMissingImports]
from dotenv import load_dotenv # pyright: ignore[reportMissingImports]
import os

# ============================================
# LOAD ENV
# ============================================

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

# ============================================
# LLM CONFIGURATION
# ============================================

llm = LLM(

    model="openai/gpt-3.5-turbo",

    api_key=api_key,

    base_url="https://openrouter.ai/api/v1",

    temperature=0.7

)

# ============================================
# AGENTS
# ============================================

# EMAIL WRITER AGENT

email_writer = Agent(

    role="Professional Email Writer",

    goal="Write professional emails",

    backstory="""
    You are an expert business email writer
    with 10 years of experience.
    """,

    verbose=True,

    llm=llm,

    allow_delegation=False

)

# SUMMARIZER AGENT

summarizer = Agent(

    role="Text Summarization Expert",

    goal="Create short summaries from long text",

    backstory="""
    You are an expert editor who summarizes
    long content into simple key points.
    """,

    verbose=True,

    llm=llm,

    allow_delegation=False

)

# DATA EXTRACTION AGENT

data_extractor = Agent(

    role="Information Extraction Specialist",

    goal="Extract names, dates, amounts, and locations from text",

    backstory="""
    You are a professional data extraction expert.
    You identify important structured information from text.
    """,

    verbose=True,

    llm=llm,

    allow_delegation=False

)

# ============================================
# TASKS
# ============================================

# EMAIL TASK

email_task = Task(

    description="""
    Write a professional email based on this request:

    {email_request}

    Include:
    - Subject line
    - Greeting
    - Professional body
    - Closing
    """,

    expected_output="Professional formatted email",

    agent=email_writer

)

# SUMMARY TASK

summary_task = Task(

    description="""
    Summarize this text:

    {text_to_summarize}

    Extract:
    - Main idea
    - Important points
    """,

    expected_output="Short bullet point summary",

    agent=summarizer

)

# EXTRACTION TASK

extraction_task = Task(

    description="""
    Extract important information from this text:

    {text_to_extract}

    Find:
    - Names
    - Dates
    - Amounts
    - Locations
    - Action items
    """,

    expected_output="Structured extracted information",

    agent=data_extractor

)

# ============================================
# CREWS
# ============================================

# EMAIL CREW

email_crew = Crew(

    agents=[email_writer],

    tasks=[email_task],

    process=Process.sequential,

    verbose=True

)

# SUMMARY CREW

summary_crew = Crew(

    agents=[summarizer],

    tasks=[summary_task],

    process=Process.sequential,

    verbose=True

)

# EXTRACTION CREW

extraction_crew = Crew(

    agents=[data_extractor],

    tasks=[extraction_task],

    process=Process.sequential,

    verbose=True

)

# ============================================
# MENU
# ============================================

def print_menu():

    print("\n" + "=" * 60)

    print("🤖 TASK AUTOMATION AGENT")

    print("=" * 60)

    print("\nChoose an option:")

    print("1. 📧 Write Professional Email")

    print("2. 📄 Summarize Text")

    print("3. 🔍 Extract Data")

    print("4. 🚪 Exit")

    print("-" * 60)

# ============================================
# EMAIL FUNCTION
# ============================================

def run_email_task():

    print("\n📧 EMAIL WRITER")

    request = input("\n👉 Enter email request: ")

    if not request:

        request = "Schedule a meeting for Tuesday at 2 PM"

    result = email_crew.kickoff(

        inputs={

            "email_request": request

        }

    )

    print("\n" + "=" * 60)

    print("📧 GENERATED EMAIL")

    print("=" * 60)

    print(result)

# ============================================
# SUMMARY FUNCTION
# ============================================

def run_summary_task():

    print("\n📄 TEXT SUMMARIZER")

    print("Paste text below.")

    print("Type DONE when finished.\n")

    lines = []

    while True:

        line = input()

        if line.upper() == "DONE":

            break

        lines.append(line)

    text = " ".join(lines)

    if not text:

        text = """
        Artificial Intelligence is transforming industries
        through automation, data analysis, and machine learning.
        Businesses use AI to improve productivity and efficiency.
        """

    result = summary_crew.kickoff(

        inputs={

            "text_to_summarize": text

        }

    )

    print("\n" + "=" * 60)

    print("📄 SUMMARY")

    print("=" * 60)

    print(result)

# ============================================
# EXTRACTION FUNCTION
# ============================================

def run_extraction_task():

    print("\n🔍 DATA EXTRACTION")

    print("Paste text below.")

    print("Type DONE when finished.\n")

    lines = []

    while True:

        line = input()

        if line.upper() == "DONE":

            break

        lines.append(line)

    text = " ".join(lines)

    if not text:

        text = """
        Meeting scheduled for December 15, 2024 at 3 PM.
        Budget approved: $25,000.
        Contact John Smith from ABC Corp.
        """

    result = extraction_crew.kickoff(

        inputs={

            "text_to_extract": text

        }

    )

    print("\n" + "=" * 60)

    print("🔍 EXTRACTED DATA")

    print("=" * 60)

    print(result)

# ============================================
# MAIN
# ============================================

if __name__ == "__main__":

    print("\n" + "=" * 60)

    print("🤖 TASK AUTOMATION AGENT READY")

    print("=" * 60)

    print("\n✅ CrewAI + OpenRouter Connected")

    while True:

        print_menu()

        try:

            choice = input("\nEnter your choice (1-4): ")

            # EMAIL
            if choice == "1":

                run_email_task()

            # SUMMARY
            elif choice == "2":

                run_summary_task()

            # EXTRACTION
            elif choice == "3":

                run_extraction_task()

            # EXIT
            elif choice == "4":

                print("\n👋 Goodbye!")

                break

            else:

                print("\n❌ Invalid choice")

        except Exception as e:

            print(f"\n❌ Error: {e}")