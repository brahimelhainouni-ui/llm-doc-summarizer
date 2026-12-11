def clean_adoc_text(text):
    
    cleaned_text = ""

    for line in text.splitlines():
        line = line.strip()

        if line == "":
            continue

        if line.startswith("="):
            line = line.lstrip("=").strip()

        cleaned_text += line + "\n"

    return cleaned_text


def clean_adoc(filename):
    
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    return clean_adoc_text(text)


def summarize(text, client=None):
    """Summarize document text with the configured OpenAI client."""
    if not text.strip():
        raise ValueError("The document contains no text to summarize.")

    if client is None:
        from dotenv import load_dotenv
        from openai import OpenAI

        load_dotenv()
        client = OpenAI()

    response = client.responses.create(
        model="gpt-4o-mini",
        instructions="You summarize documents. Write a short, clear summary.",
        input=f"Summarize the following document:\n\n{text}",
    )
    return response.output_text


if __name__ == "__main__":
    print(summarize(clean_adoc("example.adoc")))
