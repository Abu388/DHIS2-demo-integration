const BASE_URL = 'http://localhost:8000/api';

export const createPatient = async (form: any) => {
  const res = await fetch(`${BASE_URL}/register-patient/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form)
  });

  return res.json();
};

export const getPatients = async () => {
  const res = await fetch(`${BASE_URL}/patients/`);
  return res.json();
};