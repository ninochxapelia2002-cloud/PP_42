CREATE TABLE patients (
    patient_id VARCHAR(20) PRIMARY KEY,
    patient_name VARCHAR(120) NOT NULL,
    patient_phone VARCHAR(40) NOT NULL
);

CREATE TABLE doctors (
    doctor_id SERIAL PRIMARY KEY,
    doctor_name VARCHAR(120) NOT NULL,
    doctor_specialty VARCHAR(100) NOT NULL,
    clinic_room VARCHAR(40) NOT NULL
);

CREATE TABLE procedures (
    procedure_id SERIAL PRIMARY KEY,
    procedure_name VARCHAR(150) NOT NULL UNIQUE,
    cost NUMERIC(8, 2) NOT NULL
);

CREATE TABLE visits (
    visit_id VARCHAR(20) PRIMARY KEY,
    patient_id VARCHAR(20) NOT NULL REFERENCES patients(patient_id),
    doctor_id INT NOT NULL REFERENCES doctors(doctor_id),
    visit_date DATE NOT NULL,
    total_cost NUMERIC(8, 2) NOT NULL
);

CREATE TABLE visit_procedures (
    visit_id VARCHAR(20) NOT NULL REFERENCES visits(visit_id) ON DELETE CASCADE,
    procedure_id INT NOT NULL REFERENCES procedures(procedure_id),
    PRIMARY KEY (visit_id, procedure_id)
);

INSERT INTO patients (patient_id, patient_name, patient_phone) VALUES
('P-1', 'თამარ კაპანაძე', '555 111 222'),
('P-2', 'დავით მაისურაძე', '555 222 333'),
('P-3', 'ანა წერეთელი', '555 666 777');

INSERT INTO doctors (doctor_name, doctor_specialty, clinic_room) VALUES
('ნინო გოგოლაძე', 'თერაპევტი', 'Room 101'),
('გიორგი ბერიძე', 'კარდიოლოგი', 'Room 204');

INSERT INTO procedures (procedure_name, cost) VALUES
('კონსულტაცია', 70.00),
('სისხლის ანალიზი', 50.00),
('ეკგ', 70.00),
('ექოსკოპია', 110.00);

INSERT INTO visits (visit_id, patient_id, doctor_id, visit_date, total_cost) VALUES
('V-10', 'P-1', 1, '2026-10-05', 120.00),
('V-11', 'P-1', 2, '2026-10-12', 180.00),
('V-12', 'P-2', 1, '2026-10-15', 70.00),
('V-13', 'P-3', 2, '2026-10-18', 140.00);

INSERT INTO visit_procedures (visit_id, procedure_id) VALUES
('V-10', 1),
('V-10', 2),
('V-11', 3),
('V-11', 4),
('V-12', 1),
('V-13', 1),
('V-13', 3);


SELECT
    v.visit_id,
    v.visit_date,
    p.patient_id,
    p.patient_name,
    p.patient_phone,
    d.doctor_name,
    d.doctor_specialty,
    d.clinic_room,
    STRING_AGG(pr.procedure_name, ', ' ORDER BY pr.procedure_id) AS procedures_done,
    v.total_cost
FROM visits v
JOIN patients p ON v.patient_id = p.patient_id
JOIN doctors d ON v.doctor_id = d.doctor_id
LEFT JOIN visit_procedures vp ON v.visit_id = vp.visit_id
LEFT JOIN procedures pr ON vp.procedure_id = pr.procedure_id
GROUP BY
    v.visit_id,
    v.visit_date,
    p.patient_id,
    p.patient_name,
    p.patient_phone,
    d.doctor_name,
    d.doctor_specialty,
    d.clinic_room,
    v.total_cost
ORDER BY v.visit_id;