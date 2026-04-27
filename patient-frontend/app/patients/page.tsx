'use client';
import PatientTable from '../components/PatientTable';
import { usePatients } from '../hooks/usePatients';

export default function PatientsPage() {
  const { patients, loading, error } = usePatients();

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <main>
      <h1>Patient List</h1>
      <PatientTable patients={patients} />
    </main>
  );
}