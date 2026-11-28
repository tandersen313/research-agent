import anthropic

client = anthropic.Anthropic()
company = input("Company name: ")

reply = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=500,
    messages=[{"role": "user", "content": f"In 3 sentences, what does {company} do?"}],
)

print(reply.content[0].text)
