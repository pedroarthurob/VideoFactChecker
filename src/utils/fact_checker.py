import requests

API_KEY = "AIzaSyBeWm8wjNQ5s9Fod3pNsr1V2T-8pz3f8gY"
url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

def fact_checker(claim: str):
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
        "query": query,
        "pageSize": 5,
        "key": API_KEY
    }

    response = requests.get(url, params=params)
    # print(f"Fact checker response: {response.json()}")

    if len(response.json()) != 0 and response.status_code == 200:
        return response.json()
    else:
        return {}