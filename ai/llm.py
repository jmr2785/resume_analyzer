import os
import traceback

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

load_dotenv()

API_KEY = os.getenv("IBM_API_KEY")
PROJECT_ID = os.getenv("IBM_PROJECT_ID")
URL = os.getenv("IBM_URL")


def generate_response(prompt):
    print("\n================ IBM GRANITE =================")

    print("IBM_URL:", URL)
    print("PROJECT_ID:", PROJECT_ID)
    print("API KEY FOUND:", bool(API_KEY))

    try:
        credentials = Credentials(
            url=URL,
            api_key=API_KEY
        )

        model = ModelInference(
            model_id="ibm/granite-4-h-small",
            credentials=credentials,
            project_id=PROJECT_ID,
            params={
                "temperature": 0,
                "max_new_tokens": 1000,
                "top_p": 1
            }
        )

        print("Sending request to IBM Granite...")

        response = model.generate_text(
            prompt=prompt
        )

        print("\n========== RAW RESPONSE ==========")
        print(response)
        print("==================================\n")

        if response is None:
            return """
Professional Summary

IBM Granite returned an empty response.

Skills

Unavailable

Strengths

Unavailable

Weaknesses

Empty response from model.

Suggestions

Check model configuration.
"""

        if isinstance(response, str):
            return response

        return str(response)

    except Exception as e:
        print("\n========== IBM ERROR ==========")
        traceback.print_exc()
        print("================================\n")

        return f"""
Professional Summary

IBM Granite connection failed.

Skills

Unavailable

Strengths

Application reached IBM integration.

Weaknesses

{str(e)}

Suggestions

Check IBM_API_KEY
Check IBM_PROJECT_ID
Check IBM_URL
Check Runtime association
Check Granite model access
"""