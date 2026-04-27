import requests
import os

def get_dhis2_session():
    session = requests.Session()
    session.auth = (os.getenv('DHIS2_USERNAME'), os.getenv('DHIS2_PASSWORD'))
    session.headers.update({'Content-Type': 'application/json'})
    return session

def create_patient_in_dhis2(patient_data):
    session = get_dhis2_session()
    base_url = os.getenv('DHIS2_BASE_URL')
    
    # Your DHIS2 metadata IDs
    PATIENT_TYPE_ID = "QltSdnv7otb"
    ORG_UNIT_ID = "O6uvpzGd5pu"
    NAME_ATTR_ID = "eTznKOCU0hz"
    AGE_ATTR_ID = "xtX8BbxT7k3"
    PHONE_ATTR_ID = "qSPxGzchr8Y"
    PROGRAM_ID = "kByzLta87TX"
    REGISTRATION_STAGE_ID = "kQUyvxCDI8Q"
    SYMPTOMS_DE_ID = "KNuUzeSwaJ1"
    DIAGNOSIS_DE_ID = "cClpoiXLNPx"
        
    # Step 1: Create tracked entity (patient)
    te_payload = {
        "trackedEntities": [{
            "trackedEntityType": PATIENT_TYPE_ID,
            "orgUnit": ORG_UNIT_ID,
            "attributes": [
                {"attribute": NAME_ATTR_ID, "value": patient_data["full_name"]},
                {"attribute": AGE_ATTR_ID, "value": patient_data["age"]},
                {"attribute": PHONE_ATTR_ID, "value": patient_data["phone"]}
            ]
        }]
    }
    
    url = f"{base_url}/api/tracker?async=false"
    response = session.post(url, json=te_payload)
    print("DEBUG Step1 (create TE) status:", response.status_code)
    print("DEBUG Step1 response:", response.text)
    if response.status_code != 200:
        return {"error": f"Failed to create TE: {response.text}"}
    
    data = response.json()
    te_id = data["bundleReport"]["typeReportMap"]["TRACKED_ENTITY"]["objectReports"][0]["uid"]
    print("DEBUG Extracted te_id:", te_id)
    
    # Step 2: Create enrollment (with incident date)
    enrollment_payload = {
        "enrollments": [{
            "trackedEntity": te_id,
            "program": PROGRAM_ID,
            "orgUnit": ORG_UNIT_ID,
            "enrolledAt": "2026-04-27T00:00:00.000Z",
            "occurredAt": "2026-04-27T00:00:00.000Z"
        }]
    }
    enroll_response = session.post(url, json=enrollment_payload)
    print("DEBUG Step2 (create enrollment) status:", enroll_response.status_code)
    print("DEBUG Step2 response:", enroll_response.text)
    if enroll_response.status_code != 200:
        return {"error": f"Failed to create enrollment: {enroll_response.text}"}
    
    enroll_data = enroll_response.json()
    enrollment_id = enroll_data["bundleReport"]["typeReportMap"]["ENROLLMENT"]["objectReports"][0]["uid"]
    print("DEBUG Extracted enrollment_id:", enrollment_id)
    
    # Step 3: Create event linked to the enrollment (with occurredAt)
    event_payload = {
        "events": [{
            "trackedEntity": te_id,
            "enrollment": enrollment_id,
            "program": PROGRAM_ID,
            "orgUnit": ORG_UNIT_ID,
            "programStage": REGISTRATION_STAGE_ID,
            "occurredAt": "2026-04-27T00:00:00.000Z",
            "eventDate": "2026-04-27T00:00:00.000Z",
            "dataValues": [
                {"dataElement": SYMPTOMS_DE_ID, "value": patient_data["symptoms"]},
                {"dataElement": DIAGNOSIS_DE_ID, "value": patient_data["diagnosis"]}
            ]
        }]
    }
    event_response = session.post(url, json=event_payload)
    print("DEBUG Step3 (create event) status:", event_response.status_code)
    print("DEBUG Step3 response:", event_response.text)
    if event_response.status_code != 200:
        return {"error": f"Failed to create event: {event_response.text}"}
    
    return {"success": True, "trackedEntityId": te_id, "enrollmentId": enrollment_id}