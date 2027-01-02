CREATE TABLE patients (
  id         uuid PRIMARY KEY,
  full_name  text NOT NULL,
  cpf        text NOT NULL UNIQUE,
  phone      text NOT NULL,
  email      text
);

CREATE TABLE clinics (
  id    uuid PRIMARY KEY,
  name  text NOT NULL,
  city  text NOT NULL
);

CREATE TABLE appointments (
  id          uuid PRIMARY KEY,
  patient_id  uuid NOT NULL REFERENCES patients (id),
  clinic_id   uuid NOT NULL REFERENCES clinics (id),
  specialty   text NOT NULL,  -- 'oncologia', 'psiquiatria', 'infectologia', ...
  starts_at   timestamptz NOT NULL,
  status      text NOT NULL DEFAULT 'booked'
);
