import { useEffect, useState } from 'react';
import { getPatients } from '../services/patientService';
import { Patient } from '../types/patient';

export const usePatients = () => {
  const [patients, setPatients] = useState<Patient[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    getPatients()
      .then(data => {
        if (data.success) setPatients(data.patients);
        else setError(data.error);
      })
      .catch(err => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return { patients, loading, error };
};