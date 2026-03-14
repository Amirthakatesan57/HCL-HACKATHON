import { useEffect, useState } from 'react';
import api from '../../api/axios';
import { useAuth } from '../../context/AuthContext';

export default function ProviderDashboard() {
  const [patients, setPatients] = useState([]);
  const { logout } = useAuth();

  useEffect(() => {
    const fetchPatients = async () => {
      try {
        const res = await api.get('/provider/patients');
        setPatients(res.data);
      } catch (err) {
        console.error("Failed to load patients", err);
      }
    };
    fetchPatients();
  }, []);

  return (
    <div style={{ padding: '2rem' }}>
      <header style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '2rem' }}>
        <h1>Provider Dashboard</h1>
        <button onClick={logout} style={{ padding: '0.5rem 1rem' }}>Logout</button>
      </header>

      <div style={{ background: '#f9f9f9', padding: '1rem', borderRadius: '8px' }}>
        <h2>Patient Compliance Overview</h2>
        <table style={{ width: '100%', textAlign: 'left', borderCollapse: 'collapse' }}>
          <thead>
            <tr style={{ borderBottom: '2px solid #ddd' }}>
              <th style={{ padding: '0.5rem' }}>Name</th>
              <th style={{ padding: '0.5rem' }}>Email</th>
              <th style={{ padding: '0.5rem' }}>Status</th>
              <th style={{ padding: '0.5rem' }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {patients.map((p) => (
              <tr key={p._id} style={{ borderBottom: '1px solid #eee' }}>
                <td style={{ padding: '0.5rem' }}>{p.full_name}</td>
                <td style={{ padding: '0.5rem' }}>{p.email}</td>
                <td style={{ padding: '0.5rem' }}>
                  <span style={{ 
                    color: p.compliance_status === 'Compliant' ? 'green' : 'red',
                    fontWeight: 'bold'
                  }}>
                    {p.compliance_status}
                  </span>
                </td>
                <td style={{ padding: '0.5rem' }}>
                  <button style={{ color: 'blue', background: 'none', border: 'none', cursor: 'pointer' }}>
                    View Details
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}