import { useState } from "react";
import API from "../services/api";

export default function Register() {
  const [form, setForm] = useState({
    full_name: "",
    email: "",
    password: "",
    role: "farmer",
  });

  const [message, setMessage] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleRegister = async (e) => {
    e.preventDefault();

    try {
      const response = await API.post(
        "/auth/register",
        form
      );

      console.log(response.data);

      setMessage("Registration successful ✅");
    } catch (error) {
      console.error(error.response?.data || error);

      setMessage("Registration failed ❌");
    }
  };

  return (
    <div
      style={{
        padding: "20px",
        border: "1px solid #ddd",
        borderRadius: "10px",
        maxWidth: "400px",
      }}
    >
      <h2>Register</h2>

      <form onSubmit={handleRegister}>

        <input
          type="text"
          name="full_name"
          placeholder="Full Name"
          value={form.full_name}
          onChange={handleChange}
          required
        />

        <br />
        <br />

        <input
          type="email"
          name="email"
          placeholder="Email"
          value={form.email}
          onChange={handleChange}
          required
        />

        <br />
        <br />

        <input
          type="password"
          name="password"
          placeholder="Password"
          value={form.password}
          onChange={handleChange}
          required
        />

        <br />
        <br />

        <select
          name="role"
          value={form.role}
          onChange={handleChange}
        >
          <option value="farmer">Farmer</option>
          <option value="researcher">Researcher</option>
          <option value="admin">Admin</option>
        </select>

        <br />
        <br />

        <button type="submit">
          Register
        </button>

      </form>

      <p>{message}</p>
    </div>
  );
}