import requests
import os

def get_dhis2_session():
    session = requests.Session()
    session.auth = (os.getenv('DHIS2_USERNAME'), os.getenv('DHIS2_PASSWORD'))
    session.headers.update({'Content-Type': 'application/json'})
    return session

def fetch_all_patients():
    session = get_dhis2_session()
    base_url = os.getenv('DHIS2_BASE_URL')
    
    # Attribute IDs
    NAME_ATTR_ID = "eTznKOCU0hz"
    AGE_ATTR_ID = "xtX8BbxT7k3"
    PHONE_ATTR_ID = "qSPxGzchr8Y"
    
    # Use GET request to /api/tracker/trackedEntities (the endpoint that works)
    url = f"{base_url}/api/tracker/trackedEntities?trackedEntityType=QltSdnv7otb&fields=trackedEntity,createdAt,attributes"    
    response = session.get(url)
    
    if response.status_code != 200:
        return {"error": f"Failed to fetch patients: {response.text}"}
    
    data = response.json()
    
    # The response contains a "trackedEntities" array (not "instances")
    tracked_entities = data.get("trackedEntities", [])
    patients = []
    
    for te in tracked_entities:
        patient = {
            "id": te.get("trackedEntity"),
            "created": te.get("createdAt"),
            "name": None,
            "age": None,
            "phone": None
        }
        for attr in te.get("attributes", []):
            attr_id = attr.get("attribute")
            value = attr.get("value")
            if attr_id == NAME_ATTR_ID:
                patient["name"] = value
            elif attr_id == AGE_ATTR_ID:
                patient["age"] = value
            elif attr_id == PHONE_ATTR_ID:
                patient["phone"] = value
        patients.append(patient)
    
    return {"success": True, "patients": patients}