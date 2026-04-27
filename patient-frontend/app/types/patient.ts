export interface Patient {
  id: string;
  name: string;
  age: number;
  phone: string;
  created: string;
}

export interface PatientFormData {
  full_name: string;
  age: string;
  phone: string;
  symptoms: string;
  diagnosis: string;
}