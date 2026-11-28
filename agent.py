import anthropic

client = anthropic.Anthropic()
company = input("Company name: ")
role = input("Role: ")

prompt = f"""Research {company} using web search and write a one-page interview brief for a
{role} candidate. Include: what they do, main products, recent news
from the last 6 months, key competitors, and 5 likely interview questions. Keep it concise."""

reply = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=6000,
    tools=[{"type": "web_search_20250305", "name": "web_search", "max_uses": 5}],
    messages=[{"role": "user", "content": prompt}],
)

brief = "".join(block.text for block in reply.content if block.type == "text")

filename = (company + "-" + role).lower().replace(" ", "-") + "-brief.md"
with open(filename, "w") as f:
    f.write(brief)

print(brief)
print(f"\nSaved to {filename}")
