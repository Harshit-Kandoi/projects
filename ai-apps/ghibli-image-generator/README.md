# Ghibli-style image generator

A short experiment turning a prompt and a photo into a Ghibli-style picture with the Gemini API.

## Files

| Path | What it holds |
|---|---|
| `Ghibli.ipynb` | The experiment |
| `Cat.jpeg` | Input image |
| `ghibli_result2.jpg` | Sample result |

![Sample result](ghibli_result2.jpg)

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/ai-apps/ghibli-image-generator"
pip install google-genai pillow jupyter
jupyter notebook Ghibli.ipynb
```

Put your own Gemini API key in place of `YOUR_GEMINI_API_KEY`. Do not commit it.

---
[← All projects](../../README.md)
