from dotenv import load_dotenv
import requests
import os

load_dotenv()

API_KEY = os.getenv("FACT_CHECKER_API_KEY")
url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

def fact_checker(claim: str) -> dict:   
    """
    Check the veracity of a claim using Google's Fact Check Tools API.

    Args:
        claim: The textual claim to verify.

    Returns:
        A dictionary containing fact-check results related to the claim.
        If no results are found or an error occurs, returns an empty dictionary.
    """
    query = claim
    params = {
        "query": claim,
        "pageSize": 5,
        "key": API_KEY
    }

    response = requests.get(url, params=params)
    # print(f"Fact checker response: {response.json()}")

    if response.status_code == 200 and response.json():
        return response.json()
    else:
        return {}