# Patient Follow-up System with DHIS2 Integration

A full‑stack application that records patient visits and clinical data, then pushes the data to a DHIS2 instance (tracker) and pulls it back for display. Built with Next.js (TypeScript), Django, and the DHIS2 Web API.

## Architecture

Next.js (Frontend) → Django (Backend) → DHIS2 (Public API)
Next.js (Display) ← Django (Backend) ← DHIS2


- Frontend: Next.js with TypeScript – patient registration form + patient list view.
- Backend: Django + Django REST Framework – authenticates with DHIS2, transforms data, and bridges API calls.
- DHIS2: Public demo server (`play.im.dhis2.org/dev`) – stores patient data using the tracker model (Tracked Entity, Attributes, Program, Program Stage, Events).

## Features

- Register a patient with full name, age, phone, symptoms, and diagnosis.
- Automatically create a tracked entity (patient), enroll in a follow‑up program, and add a registration event.
- View all registered patients in a table (ID, name, age, phone, creation date).
- Uses DHIS2’s modern tracker endpoint (`/api/tracker`) with synchronous mode (`?async=false`).

## Technology Stack

| Layer       | Tools                                                                 |
|-------------|-----------------------------------------------------------------------|
| Frontend    | Next.js 16, TypeScript, React hooks, Fetch API                        |
| Backend     | Django 6, Django REST Framework, `requests`, `python-dotenv`          |
| Integration | DHIS2 Web API (basic auth, JSON payloads)                             |
| Other       | CORS headers, environment variables, session‑based DHIS2 authentication |

## Prerequisites

- Python 3.10+ and pip
- Node.js 18+ and npm
- A DHIS2 instance (public demo or local).  
  This project uses `https://play.im.dhis2.org/dev` – note: the demo server resets every night.

## DHIS2 Metadata Setup (One‑time)

You must create the following metadata in your DHIS2 instance (Maintenance app).  
Replace the IDs in the Django code with the ones you generate.

| Metadata Type           | Name                      | Example ID (yours will differ) |
|-------------------------|---------------------------|--------------------------------|
| Tracked Entity Type     | Patient (bobPatient)      | `QltSdnv7otb`                  |
| Attribute (Full Name)   | bobName                   | `eTznKOCU0hz`                  |
| Attribute (Age)         | bobAge                    | `xtX8BbxT7k3`                  |
| Attribute (Phone)       | bobPhone                  | `qSPxGzchr8Y`                  |
| Program                 | Outpatient Follow‑up      | `kByzLta87TX`                  |
| Program Stage           | Registration              | `kQUyvxCDI8Q`                  |
| Data Element (Symptoms) | bobSymptoms               | `KNuUzeSwaJ1`                  |
| Data Element (Diagnosis)| bobDiagnosis              | `cClpoiXLNPx`                  |
| Organisation Unit       | Bo                        | `O6uvpzGd5pu`                  |

Important permissions: For each of the above (TE type, Program, Program Stage), set Public access → “Can capture and view”. Also assign the organisation unit `Bo` to the Program (Edit program → Organisation units → add Bo). Clear the system cache afterwards.

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/patient-followup-dhis2.git
cd patient-followup-dhis2

2. Backend (Django)
bash
cd patient_backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
Create a .env file in the same folder as manage.py:

DHIS2_BASE_URL=https://play.im.dhis2.org/dev
DHIS2_USERNAME=admin
DHIS2_PASSWORD=district

Apply migrations and run the server:

bash
python manage.py migrate
python manage.py runserver
Django will run at http://localhost:8000.


3. Frontend (Next.js)
Open a new terminal:

bash
cd patient-frontend
npm install
npm run dev
Next.js will run at http://localhost:3000.

API Endpoints (Django)
Method	Endpoint	Description
POST	/api/register-patient/	Accepts patient JSON, pushes to DHIS2
GET	/api/patients/	Returns list of all patients from DHIS2
Example POST body for /api/register-patient/
json
{
  "full_name": "John Doe",
  "age": 30,
  "phone": "+123456789",
  "symptoms": "Fever, cough",
  "diagnosis": "Malaria"
}
Usage
Open http://localhost:3000 – you’ll see the patient registration form.

Fill in the fields and submit. On success, you’ll see a message with the patient DHIS2 ID.

Navigate to http://localhost:3000/patients to see the table of all registered patients.

You can also verify the data directly in the DHIS2 demo instance:

Login to https://play.im.dhis2.org/dev (admin/district)

Use Tracker Capture app → search for the patient ID or name.

Important Notes
The public demo server (play.im.dhis2.org/dev) resets every night. All metadata and patient data are lost daily.

For persistent development, set up a local DHIS2 instance or export/import your metadata each day.

The DHIS2 tracker endpoint is used with async=false to get immediate responses.

CORS is enabled in Django only for development (CORS_ALLOW_ALL_ORIGINS = True). Adjust for production.

