import { useState, useEffect } from "react";

function Dashboard() {
  const [title, setTitle] = useState("");
  const [list, setList] = useState([]);

  const saveData = async (e) => {
    e.preventDefault();

    const response = await fetch("http://127.0.0.1:5000/save", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ title })
    });

    const data = await response.json();
    alert(data.message);
    setTitle("");
    fetchData();
  };

  const fetchData = async () => {
    const response = await fetch("http://127.0.0.1:5000/fetch");
    const data = await response.json();
    setList(data);
  };

  useEffect(() => {
    fetchData();
  }, []);

  return (
    <div className="container">
      <h2>Dashboard</h2>

      <form onSubmit={saveData} className="form">
        <input
          type="text"
          placeholder="Enter title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <button type="submit">Save</button>
      </form>

      <ul>
        {list.map((item) => (
          <li key={item.id}>{item.title}</li>
        ))}
      </ul>
    </div>
  );
}

export default Dashboard;
