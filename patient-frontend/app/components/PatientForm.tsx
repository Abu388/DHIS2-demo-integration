'use client';
import { useState } from 'react';
import { createPatient } from '../services/patientService';
import { PatientFormData } from '../types/patient';


export default function PatientForm() {
  const [form, setForm] = useState<PatientFormData>({
    full_name: '',
    age: '',
    phone: '',
    symptoms: '',
    diagnosis: ''
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState('');

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setResult('');

    try {
      const data = await createPatient(form);
      setResult(`Patient created with ID: ${data.trackedEntityId}`);
    } catch (err: any) {
      setResult(`Error: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="full_name" placeholder="Full Name" onChange={handleChange} required />
      <input name="age" type="number" placeholder="Age" onChange={handleChange} required />
      <input name="phone" placeholder="Phone" onChange={handleChange} required />
      <input name="symptoms" placeholder="Symptoms" onChange={handleChange} required />
      <input name="diagnosis" placeholder="Diagnosis" onChange={handleChange} required />
      <button style={{cursor:'pointer'}} disabled={loading}>Submit</button>

      {result && <p>{result}</p>}
    </form>
  );
}