# AsciiDoc Summarizer

Upload a UTF-8 AsciiDoc file, generate a short summary and download it as plain text. The Python app removes heading markers and blank lines before sending the document text to OpenAI.

## Example

[View the sample document](example.adoc). It describes a dashboard update and the finance team's release check.

**Illustrative summary:** The dashboard shows annual revenue and profit margin. Before each release, the finance team verifies both figures against the source CSV.

You can read this example without an API key. Live summaries require your own key and may vary.

## Run locally

From the repository directory, install the dependencies and launch Streamlit:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For live summaries, set OPENAI_API_KEY in your environment or create a local .env file containing `OPENAI_API_KEY=your-key`. Upload example.adoc and click **Summarize**. Only upload text you intend to send to OpenAI.

## Docker

Create the .env file described above, then run `docker compose up --build` and open http://localhost:8501.

## Tests

Run `python -m unittest -v`. The two offline tests check empty input and the path from AsciiDoc cleanup to summary output using a simulated API response. GitHub Actions runs the tests and builds the Docker image on pushes and pull requests.
