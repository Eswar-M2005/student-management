import { useState } from "react";
import API from "../services/api";

function StudentForm({ fetchStudents }) {
  const [student, setStudent] = useState({
    name: "",
    roll_number: "",
    department: "",
    email: "",
  });

  const handleChange = (e) => {
    setStudent({
      ...student,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async () => {
    try {
      await API.post("/students", student);

      alert("Student Added Successfully!");

      setStudent({
        name: "",
        roll_number: "",
        department: "",
        email: "",
      });

      fetchStudents();
    } catch (error) {
      console.error(error);
      alert("Error adding student");
    }
  };

  return (
    <div className="form-container">
      <h2>Add Student</h2>

      <input
        type="text"
        name="name"
        placeholder="Name"
        value={student.name}
        onChange={handleChange}
      />

      <input
        type="text"
        name="roll_number"
        placeholder="Roll Number"
        value={student.roll_number}
        onChange={handleChange}
      />

      <input
        type="text"
        name="department"
        placeholder="Department"
        value={student.department}
        onChange={handleChange}
      />

      <input
        type="email"
        name="email"
        placeholder="Email"
        value={student.email}
        onChange={handleChange}
      />

      <button onClick={handleSubmit}>Add Student</button>
    </div>
  );
}

export default StudentForm;