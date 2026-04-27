import Link from 'next/link';
import PatientForm from './components/PatientForm';

export default function Home() {
  return (
    <main>
      <h1>Register Patient</h1>
      <PatientForm />
      <Link href="/patients">View All Patients</Link>
    </main>
  );
}