from dotenv import load_dotenv
import requests
import os
<<<<<<< Updated upstream
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FACT_CHECKER_API_KEY")
url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

def fact_checker(claim: str) -> dict:   
=======

load_dotenv()

# API_KEY = "AIzaSyBeWm8wjNQ5s9Fod3pNsr1V2T-8pz3f8gY"

URL = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
API_KEY = os.getenv('GOOGLE_API_KEY')


def fact_checker(claim: str, language: str = "pt-BR") -> {}:   
>>>>>>> Stashed changes
    """
    Check the veracity of a claim using Google's Fact Check Tools API.

    Args:
        claim: The textual claim to verify.

    Returns:
        A dictionary containing fact-check results related to the claim.
        If no results are found or an error occurs, returns an empty dictionary.
    """    
    params = {
<<<<<<< Updated upstream
        "query": claim,
=======
        "query": query,
        "languageCode": language,
>>>>>>> Stashed changes
        "pageSize": 5,
        "key": API_KEY
    }

    response = requests.get(URL, params=params)

    if response.status_code == 200 and response.json():
        return response.json()
    else:
        return {}