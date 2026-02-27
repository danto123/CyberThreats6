import requests
import json
import httpx
from dotenv import load_dotenv
import os
from langchain_core.documents import Document


from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI



load_dotenv()


api_key  = os.getenv("API_KEY")

def fetch_otx():
    http_client=client
    url = "https://otx.alienvault.com/api/v1/pulses/subscribed"
    headers = {"X-OTX-API-KEY": api_key}
    return http_client.get(url, headers=headers).json()

client = httpx.Client(verify=False)
data = fetch_otx()




print(json.dumps(data, indent=4))

docs = []
for pulse in data.get("results", []):   # Loop through each pulse in the API response
    indicators = pulse.get("indicators", [])  # Each pulse has multiple indicators
    for ind in indicators:              # Loop through each indicator inside the pulse
        doc = Document(                 # Create a LangChain Document for each indicator
            page_content=f"Indicator: {ind.get('indicator')} (type: {ind.get('type')})",
            metadata={                  # Attach structured metadata for filtering/search
                "id": ind.get("id"),
                "created": ind.get("created"),
                "tags": pulse.get("tags", []),
                "countries": pulse.get("targeted_countries", []),
                "malware": pulse.get("malware_families", []),
                "attack_ids": pulse.get("attack_ids", []),
                "references": pulse.get("references", []),
                "industries": pulse.get("industries", [])
            }
        )
        docs.append(doc)              

print("\n\n Printing.......\n\n")
print(docs)




import json

# Convert docs into serializable dictionaries
docs_dicts = []
for doc in docs:
    docs_dicts.append({
        "page_content": doc.page_content,
        "metadata": doc.metadata
    })

# Save to a JSON file
with open("otx_docs.json", "w", encoding="utf-8") as f:
    json.dump(docs_dicts, f, indent=4)

print("Saved docs to otx_docs.json")
