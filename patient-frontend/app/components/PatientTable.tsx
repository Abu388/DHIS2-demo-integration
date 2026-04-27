import { Patient } from '../types/patient';
export default function PatientTable({ patients }: { patients: Patient[] }) {
  return (
    <table border={1} cellPadding={8}>
      <thead>
        <tr>
          <th>ID</th><th>Name</th><th>Age</th><th>Phone</th><th>Created</th>
        </tr>
      </thead>
      <tbody>
        {patients.map(p => (
          <tr key={p.id}>
            <td>{p.id}</td>
            <td>{p.name || '—'}</td>
            <td>{p.age || '—'}</td>
            <td>{p.phone || '—'}</td>
            <td>{new Date(p.created).toLocaleString()}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}