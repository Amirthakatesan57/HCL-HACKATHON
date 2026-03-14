import { useEffect, useState } from 'react';
import api from '../../api/axios';
import { useAuth } from '../../context/AuthContext';

export default function PatientDashboard() {
  const [data, setData] = useState(null);
  const { logout, user } = useAuth();

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await api.get('/patient/dashboard');
        setData(res.data);
      } catch (err) {
        console.error(err);
      }
    };
    fetchData();
  }, []);

  if (!data) return <div>Loading...</div>;

  return (
    <div style={{ padding: '2rem' }}>
      <header style={{ display: 'flex', justifyContent: 'space-between' }}>
        <h1>{data.welcome}</h1>
        <button onClick={logout}>Logout</button>
      </header>
      
      <section style={{ margin: '2rem 0' }}>
        <h2>Wellness Goals</h2>
        <div style={{ display: 'flex', gap: '1rem' }}>
          {data.goals.map((g, i) => (
            <div key={i} style={{ border: '1px solid #ccc', padding: '1rem', borderRadius: '8px' }}>
              <h3>{g.title}</h3>
              <p>{g.current} / {g.target} {g.unit}</p>
              <progress value={g.current} max={g.target} />
            </div>
          ))}
        </div>
      </section>

      <section style={{ margin: '2rem 0' }}>
        <h2>Reminders</h2>
        <ul>
          {data.reminders.map((r, i) => (
            <li key={i}>{r.title} - {r.date}</li>
          ))}
        </ul>
      </section>

      <section style={{ background: '#e6f7ff', padding: '1rem', borderRadius: '8px' }}>
        <h3>💡 Health Tip of the Day</h3>
        <p>{data.health_tip}</p>
      </section>
    </div>
  );
}