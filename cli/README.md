# Overview
mealchk-cli provides an experimental CLI for detecting potential artificial or processed ingredients in food labels.

Please note that due to the way manufacturers label food, in some cases some ingredients may not always be detected.

This tool should not be used alone, but rather to supplement other checks.

# Screenshots

**Example #1 (Original image + mealchk-cli output, using google cloud vision):**

<img src="https://github.com/user-attachments/assets/17c38445-22d1-48e0-a1ee-236e6f27f338" alt="Example 1" width="720" />

**Example #2 (Original image + mealchk-cli output, using local pytesseract):**

<img src="https://github.com/user-attachments/assets/c5e48545-e267-490c-b17b-e8de1fdcbb49" alt="Example 2" width="720" />

# Image recognition providers
Multiple methods of image recognition are available to use, currently the following are supported:

* local (default, via pytesseract)
* AWS Rekognition (boto3)
* Google Cloud (google-cloud-vision)
* OpenRouter (vision models, defaults to `openrouter/free`)

The provider can be selected via the `-p` / `--provider` CLI flag (defaults to `local`). You can also add your own image recognition providers within ```providers/```

# Installation & Setup

## Provider plugins

Configuration is only required for the active provider plugin that is enabled. Feel free to skip, for example, the Google Cloud configuration if you are only using local or AWS.

### Local (Pytesseract)
#### MacOS

```brew install tesseract```

### Google Cloud (gcloud)
#### Configure API key
Ensure that a valid API key is set via the GOOGLE_APPLICATION_CREDENTIALS environment variable.

```export GOOGLE_APPLICATION_CREDENTIALS="/home/you/project-000-fff.json"```

### AWS Rekognition (aws)
#### Configure credentials
Configure AWS credentials and region via `aws configure` or environment variables:

```
export AWS_ACCESS_KEY_ID="your-access-key-id"
export AWS_SECRET_ACCESS_KEY="your-secret-access-key"
export AWS_DEFAULT_REGION="us-east-1"
```

### OpenRouter (openrouter)
#### Configure API key
Set your OpenRouter API key via the `OPENROUTER_API_KEY` environment variable. By default, the provider uses `openrouter/free`, which automatically routes image requests to an available free vision model. You can optionally override the model via `OPENROUTER_MODEL`.

```
export OPENROUTER_API_KEY="your-openrouter-api-key"
# Optional: override the default model (default: openrouter/free)
export OPENROUTER_MODEL="openrouter/free"
```

# Executing

```
# Create virtualenv
python3 -m venv ./virtualenv

# Activate virtualenv
source ./virtualenv/bin/activate

# Install requirements via pip
pip3 install -r requirements.txt

# Run program
python main.py mealchk-cli
```

# Example usage:

**Example 1 (single image):**

```python3 main.py img/sample/ingredients1.jpg```

**Example 2 (multiple images):**

```python3 main.py img/sample/ingredients2.jpg img/sample/ingredients3.jpg```

**Example 3 (specifying a provider):**

```python3 main.py --provider openrouter img/sample/ingredients1.jpg```

## Sample images

Sample images are provided in img/sample. 

Future versions of mealchk may integrate webcam.

# Credit

Developed by Ricky Hewitt <ricky@rickyhewitt.dev>

# License
Licensed under GNU GPL v3.
