#ChatBot code NL2SQL
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from google.cloud import bigquery
from memory import add_to_memory, get_conversation_history
import re
# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

# Setup constants
project_id = os.getenv("PROJECT_ID")
dataset_id = os.getenv("DATASET_ID")
table_name = os.getenv("TABLE_NAME")
full_table_id = f"{project_id}.{dataset_id}.{table_name}"

columns = "name, rating, genre, year, released, score, votes, director, writer, star, country, budget, gross, company, runtime"

# Initialize LLM and BigQuery client
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.2)
bq_client = bigquery.Client()

# Prompt templates
sql_prompt = PromptTemplate.from_template("""
You are a data analyst working with Google BigQuery.

previous Conversation Context:
{conversation_history}
                                          
Table Format:
- Table ID: `{full_table_id}`

Table Metadata:
- Columns: {columns}
  (Each column represents specific attributes of the movie dataset. For example:
    - name: Movie title
    - rating: Certification rating (e.g., PG, R)
    - genre: Type of movie (e.g., Action, Drama)
    - year: Year of release 
    - released: Full release date with country — format: "Month DD, YYYY (Country)"
      🔸 Treat this as a string.
      🔸 If sorting/filtering by date is required (e.g., to get latest movie), extract a valid date using REGEXP_EXTRACT and PARSE_DATE.
      🔸 Example for ordering by date:
    - score: IMDb rating
    - votes: Number of IMDb votes
    - director: Movie director
    - writer: Script writer
    - star: Lead actor/actress
    - country: Origin country
    - budget: Production budget in USD
    - gross: Total revenue in USD
    - company: Production house
    - runtime: Length of the movie in minutes
  )
                                          
Instructions:
- Use ONLY BigQuery SQL syntax.
- Always reference the table using the full format: `{full_table_id}`
- Output only the raw SQL query.
Got it! Here's a **crisp and clear system prompt** written exactly how you'd expect it for your NL2SQL app — highlighting the use of `LIKE` in a consistent, case-insensitive way, especially for text-based matching in `WHERE` clauses:

1. For **any text-based matching**, use `LIKE` in the `WHERE` clause.
2. Ensure **case-insensitive matching** by using this pattern:  
   `LOWER(column_name) LIKE LOWER('%Search_term%')`
3. Apply `LIKE` operator wherever there is text comparison (e.g., name, city, description, etc.).
4. Always use wildcards for partial matching:
   - `%term%` 
   - `term%` for "starts with"
   - `%term` for "ends with"
5. Stick to the exact table and column names as per the database schema.
6. Do not use `=` for text columns unless an exact match is clearly intended.
7. Ensure the final SQL query is syntactically correct and optimized for retrieval.
                                    

User Question: {question}
""")

answer_prompt = PromptTemplate.from_template("""
You are a helpful assistant. Convert the BigQuery SQL result into a clear and concise answer.

User Question: {question}
SQL Query Used: {sql}
SQL Result: {result}

Respond in simple natural language.
""")

# Output parser
sql_chain = sql_prompt | llm | StrOutputParser()
answer_chain = answer_prompt | llm | StrOutputParser()

# Clean SQL output
def clean_sql(text):
    return (
        text.replace("```", "")
            .replace("SQL", "")
            .replace("sql", "")
            .strip()
    )



def is_safe_sql(sql_query):
    """
    Returns True if the query starts with SELECT (ignoring whitespaces/comments), False otherwise.
    """
    sql_query = sql_query.strip().lower()
    # Remove SQL comments
    sql_query = re.sub(r'(--[^\n]*\n)|(/\*[\s\S]*?\*/)', '', sql_query).strip()
    return sql_query.startswith("select")


# Interactive loop
print("Welcome to your Movie Data Assistant! Ask me anything about the movie dataset. Type 'exit' to quit.")

while True:
    user_question = input("\n🧑 You: ")
    if user_question.lower() in ["exit", "quit"]:
        print("👋 Bye! Have a great day.")
        break

    try:
        # Generate SQL
        conversation_context = get_conversation_history()
        sql_query = sql_chain.invoke({
            "question": user_question,
            "columns": columns,
            "dataset_id": dataset_id,
            "project_id": project_id,
            "table_name": table_name,
            "full_table_id": full_table_id,
            "conversation_history": conversation_context
        })

        # print("\n Prompt Template Details:\n")
        # print(f" Input Variables: {sql_prompt.input_variables}")
        # print(f" Input Types: {sql_prompt.input_types}")
        # print(f" Partial Variables: {sql_prompt.partial_variables}")
        # print("\n Prompt Template:\n")
        # print(sql_prompt.template)
        # print("\n Conversation Context:\n")
        # print(conversation_context) 

        sql_query = clean_sql(sql_query)
        print("\n🤖 Generated SQL Query:\n", sql_query)
        
        if not is_safe_sql(sql_query):
            print("⚠️ Only SELECT statements are allowed. Query rejected for safety reasons.")
            continue
        
        # Execute SQL
        query_job = bq_client.query(sql_query)
        results = query_job.result()
        rows = [dict(row.items()) for row in results]

        # Get answer in natural language
        final_answer = answer_chain.invoke({
            "question": user_question,
            "sql": sql_query,
            "result": str(rows)
        })
        print("\n Answer:\n", final_answer)

        # add in memory list
        memory_entry = f"""User Question: {user_question}
            SQL Query: {sql_query}
            SQL Result: {str(rows)}
             Answer: {final_answer}"""
        add_to_memory(memory_entry)

    except Exception as e:
        print("Error:", e)
