import React, { useState } from "react";
import axios from "axios";

function DonorForm() {
  const [form, setForm] = useState({
    donor_type: "",
    food_type: "",
    quantity_kg: "",
    expiry_hrs: "",
    location_lat: "",
    location_lon: ""
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    await axios.post("http://127.0.0.1:5000/add_donor", form);
    alert("Submitted!");
  };

  return (
    <form onSubmit={handleSubmit}>
      <input placeholder="Donor Type" onChange={e => setForm({...form, donor_type: e.target.value})}/>
      <input placeholder="Food Type" onChange={e => setForm({...form, food_type: e.target.value})}/>
      <input placeholder="Quantity" onChange={e => setForm({...form, quantity_kg: e.target.value})}/>
      <input placeholder="Latitude" onChange={e => setForm({...form, location_lat: e.target.value})}/>
      <input placeholder="Longitude" onChange={e => setForm({...form, location_lon: e.target.value})}/>
      <button type="submit">Submit</button>
    </form>
  );
}

export default DonorForm;